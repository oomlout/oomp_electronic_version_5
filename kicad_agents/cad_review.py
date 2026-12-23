"""Read-only triage and consistency checks for the Terra CAD queue."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re

import yaml

from component_taxonomy import package_token
from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad_reviewed import reviewed_masters


ROOT = Path(__file__).resolve().parents[1]
QUEUE = ROOT / 'queue/terra_cad_review.csv'
RETRY = ROOT / 'queue/terra_cad_retry.csv'
ROUTES = ('variant', 'generic', 'drawing', 'conflict', 'pinout', 'fit', 'symbol', 'thermal')
DONE = {'complete', 'pilot_complete', 'not_applicable', 'partial_approved'}
PENDING = {'open', 'manual', 'definition', 'applicability'}
KINDS = ('symbol', 'machine_solder', 'hand_solder')
# Evidence searches overlap. A mention is a lead for review, never a verdict.
TOPICS = {
    'silk': r'silk',
    'courtyard': r'courtyard',
    'offboard': r'off[- ]board',
    'holes': r'^mechanical_mounting_hole_',
    'grouped': r'grouped pin',
    'temporary': r'\btmp[/\\]',
}


def read_queue(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        rows = list(csv.DictReader(stream))
    seen = set()
    for row in rows:
        key = row['id']
        if not re.fullmatch(r'[a-z0-9_]+', key) or key in seen:
            raise ValueError(f'Invalid or duplicate queue ID {key!r}')
        if row['status'] not in DONE | PENDING | {'blocked'}:
            raise ValueError(f"{key} has unknown status {row['status']!r}")
        seen.add(key)
    if not rows:
        raise ValueError('Empty CAD queue')
    return rows


def retry_rows(rows, path):
    """Join the ordered retry list to current outcomes. Never use a row index as identity."""
    by_id = {r['id']: r for r in rows}
    seen = set()
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ['route', 'id', 'next_check']:
            raise ValueError('Unexpected retry columns')
        for task in reader:
            key = task['id']
            if (key not in by_id or key in seen or task['route'] not in ROUTES
                    or None in task or not (task['next_check'] or '').strip()):
                raise ValueError(f'Invalid retry task for {key}')
            seen.add(key)
            yield {**by_id[key], **task}


def matches(row, topic):
    if topic == 'retained':
        return any(row[k] for k in KINDS)
    field = 'id' if topic == 'holes' else 'result_evidence'
    return bool(re.search(TOPICS[topic], row[field], re.I))


def load_yaml(path):
    return yaml.load(path.read_bytes(), Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader))


def verify(row, directory, source, masters, candidates, reviewed):
    """Check recorded outcomes against current files without building or publishing."""
    key, status = row['id'], row['status']
    errors = []
    if status not in PENDING and not row['result_evidence'].strip():
        errors.append('missing result evidence')
    if key in reviewed and (status not in ('complete', 'pilot_complete') or
                            any(row[k] != reviewed[key][k] for k in KINDS)):
        errors.append('reviewed master registry conflict')
    part = load_yaml(directory / 'working.yaml')
    if part.get('kicad') != source.get('kicad'):
        errors.append('source and working selections differ')
    output = directory / 'data/kicad'
    manifest = json.loads((output / 'manifest.json').read_text(encoding='utf-8'))
    if manifest['oomp_id'] != key or load_yaml(output / 'manifest.yaml') != manifest:
        errors.append('manifest ID or YAML mismatch')
    expected = 'complete' if status in ('complete', 'pilot_complete') else (
        'not_applicable' if status == 'not_applicable' else 'needs_review')
    decision = cad.decisions().get(key, {})
    if decision.get('decision') == 'partial_approved':
        expected = 'partial_approved'
        if status not in ('partial_approved', 'open', 'blocked'):
            errors.append('partial approval cannot certify the full set')
    elif status == 'partial_approved':
        errors.append('missing partial approval')
    if manifest['status'] != expected:
        errors.append(f"expected {expected}, found {manifest['status']}")
    assets = manifest['assets']
    if ({a['kind']: a['source'] for a in assets} != {k: row[k] for k in KINDS if row[k]}
            or len(assets) != len({a['kind'] for a in assets})):
        errors.append('queue and manifest master selections differ')
    if status in DONE or expected == 'partial_approved':
        if not cad.library_current(part, directory, masters, candidates):
            errors.append('library_current failed')
    else:
        # library_current intentionally returns False for every needs_review manifest.
        for asset in assets:
            path = (output / asset['file']).resolve()
            if not path.is_relative_to(output.resolve()) or not path.is_file() or (
                    hashlib.sha256(path.read_bytes()).hexdigest() != asset['sha256']):
                errors.append(f"missing or changed {asset['kind']}")
        if status == 'blocked' or (status == 'open' and row.get('route')):
            selected, _ = cad.select_sources(part, masters, candidates.get(key, {}))
            if any(selected.get(a['kind']) != a['source'] for a in assets):
                errors.append('retained asset conflicts with current source selection')
            # A new installed master or restored fallback can undo a previous hold.
            for kind in KINDS:
                name = selected.get(kind)
                if not name or row[kind]:
                    continue
                try:
                    found = masters.symbol(name) if kind == 'symbol' else masters.footprint_path(name)
                except KeyError:
                    continue  # Still unavailable on this installation.
                if found is not None:
                    errors.append(f'blocked rebuild could add {kind} from {name}')
    if row['fallback_disabled_at_start'] == 'yes' and any(
            (p.get('kicad') or {}).get('allow_project_fallback') is not False for p in (source, part)):
        errors.append('original fallback restriction missing')
    return errors


def counts(values, limit=None):
    totals = Counter(values)
    lines = [f'{name} {n}' for name, n in totals.most_common(limit)]
    if limit and len(totals) > limit:
        lines.append(f'{len(totals) - limit} more groups')
    return ', '.join(lines) or 'none'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true', help='Check selected live files and installed masters')
    parser.add_argument('--part', help='Show a single exact queue row')
    parser.add_argument('--package', help='Filter by IC taxonomy_5, e.g. soic_8')
    parser.add_argument('--topic', choices=[*TOPICS, 'retained'], help='Filter by evidence, hole ID or retained CAD')
    parser.add_argument('--status', choices=sorted(DONE | PENDING | {'blocked'}))
    parser.add_argument('--list', action='store_true', help='Print selected IDs with statuses')
    parser.add_argument('--retry', action='store_true', help='Select the 178-part retry in work order')
    parser.add_argument('--route', choices=ROUTES, help='Select one retry group')
    parser.add_argument('--next', type=int, metavar='N', help='Show the next N open retry tasks')
    args = parser.parse_args(argv)
    snapshot = QUEUE.read_bytes()
    rows = read_queue(QUEUE)
    retry = args.retry or args.route or args.next is not None
    if args.next is not None:
        if args.next < 1 or args.status not in (None, 'open'):
            parser.error('--next requires a positive count and open status')
        args.status = 'open'
    tasks = {}
    if retry or (args.verify and QUEUE.parent == RETRY.parent):
        tasks = {r['id']: r for r in retry_rows(rows, RETRY)}
        if len(tasks) != 178:
            parser.error('Expected exactly 178 retry IDs')
    if args.verify:
        masters, candidates, registry = cad.Masters(), cad.project_candidates(ROOT / 'parts'), reviewed_masters()
    selected, packages, problems = [], [], []
    if args.verify and len(rows) != 678:
        problems.append(f'December review expected 678 IDs, found {len(rows)}')
    for row in (tasks.values() if retry else rows):
        key = row['id']
        if args.next and len(selected) >= args.next:
            break
        if args.route and row['route'] != args.route:
            continue
        if key in tasks:
            row = tasks[key]
        if ((args.part and args.part != key) or (args.status and args.status != row['status'])
                or (args.topic and not matches(row, args.topic))):
            continue
        ic = row['family'].startswith('ic/')
        if args.package and not ic:
            continue
        try:
            if args.verify or (ic and (args.package or row['status'] == 'blocked')):
                source = load_yaml(ROOT / 'parts_source' / key / 'working.yaml')
            if ic and (args.package or row['status'] == 'blocked'):
                package = package_token(source)
                if args.package and args.package != package:
                    continue
                if row['status'] == 'blocked':
                    packages.append(package or 'unspecified')
            selected.append(row)
            if args.verify:
                for issue in verify(row, ROOT / 'parts' / key, source, masters, candidates, registry):
                    problems.append(f'{key}  {issue}')
        except (OSError, ValueError, TypeError, KeyError, yaml.YAMLError) as exc:
            problems.append(f'{key}  {exc}')
    if args.part and not selected and not problems:
        parser.error('No such ID in the selected queue')
    blocked = [r for r in selected if r['status'] == 'blocked']
    print(f"Selected {len(selected)} of {len(rows)} | {counts(r['status'] for r in selected)}")
    if args.next:
        remaining = sum(task['status'] == 'open' for task in tasks.values())
        print(f'{remaining} open across all retry routes | --next limits this view only')
    if retry:
        for route in ROUTES:
            group = [r for r in selected if r['route'] == route]
            if group:
                print(route, '|', counts(r['status'] for r in group))
    if blocked:
        print('Blocked families |', counts((r['family'].split('/')[0] for r in blocked), 10))
        print('Blocked IC packages |', counts(packages, 10))
        print('Overlapping evidence searches |', ', '.join(
            f'{t} {sum(matches(r, t) for r in blocked)}' for t in TOPICS))
        print('Blocked with retained assets |', sum(matches(r, 'retained') for r in blocked))
    for row in selected:
        if args.part:
            print(json.dumps(row, ensure_ascii=False, indent=2))
        elif args.list or args.next or (not retry and not args.verify and row['status'] in PENDING):
            if retry:
                print(row['status'], row['route'], row['id'], '|', row['next_check'])
            else:
                print(row['status'], row['id'])
    if QUEUE.read_bytes() != snapshot:
        problems.append('Queue changed during this check. Rerun after the writer finishes.')
    for error in problems:
        print('CHECK', error)
    if args.verify:
        print(f'Consistency errors | {len(problems)}. Physical sign-off remains separate.')
    return int(bool(problems))


if __name__ == '__main__':
    raise SystemExit(main())
