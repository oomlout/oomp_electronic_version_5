"""Validate worker evidence and prepare one coordinator decision at a time."""
import argparse
import hashlib
import json
from pathlib import Path

from kicad_agents import cad_batches as batches, cad_review as review, cad_retry


def unique(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError(f'Duplicate key {name}')
        result[name] = value
    return result


def load_reports(paths):
    reports = {}
    for path in paths:
        data = json.loads(path.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict) or not data:
            raise ValueError(f'Expected an ID to evidence mapping in {path}')
        for key, evidence in data.items():
            if key in reports:
                raise ValueError(f'Overlapping assignments for {key}')
            if (not isinstance(evidence, str) or not evidence.strip() or len(evidence.splitlines()) != 1
                    or 'Previous review:' in evidence or batches.PASS in evidence):
                raise ValueError(f'Expected one line of new findings for {key}')
            reports[key] = evidence.strip()
    return reports


def index(rows, reports):
    tasks = {r['id']: r for r in batches.work(rows)}
    unknown = set(reports) - tasks.keys()
    if unknown:
        raise ValueError(f'Outside the post-B1 pass: {sorted(unknown)}')
    return tasks


def digest(row, evidence):
    # Bind a coordinator check to one row, source and report, independent of unrelated saves.
    key = row['id']
    source = review.ROOT / 'parts_source' / key / 'working.yaml'
    data = json.dumps([row, evidence], sort_keys=True).encode()
    return hashlib.sha256(data + source.read_bytes()).hexdigest()


def record(key, reports, confirmation=None):
    """Holds only. One ID per invocation. All release decisions still use cad_retry directly."""
    snapshot = review.QUEUE.read_bytes()
    rows = review.read_queue(review.QUEUE)
    tasks = index(rows, reports)
    if key not in reports:
        raise ValueError('ID missing from worker reports')
    task = tasks[key]
    evidence = reports[key]
    batch = task['batch']
    batches.check_scope(task, batch)
    token = digest(task, evidence)
    if confirmation is not None and token != confirmation:
        raise ValueError('Review changed. Repeat the dry run.')
    idx = next(i for i, r in enumerate(rows) if r['id'] == key)
    directory = review.ROOT / 'parts' / key
    source = review.load_yaml(review.ROOT / 'parts_source' / key / 'working.yaml')
    result = cad_retry.capture(rows[idx], directory, 'blocked', evidence, recheck_batch=batch)
    issues = review.verify(result, directory, source, review.cad.Masters(),
                           review.cad.project_candidates(directory.parent), review.reviewed_masters())
    if issues:
        raise ValueError(' | '.join(issues))
    if confirmation is not None:
        if digest(task, evidence) != token:
            raise ValueError('Source changed during review')
        rows[idx] = result
        cad_retry.save(review.QUEUE, snapshot, rows)
        if review.read_queue(review.QUEUE)[idx] != result:
            raise ValueError('Saved review changed')
    return dict(id=key, batch=batch, evidence=evidence, saved=confirmation is not None, token=token)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reports', nargs='+', type=Path)
    parser.add_argument('--hold', metavar='EXACT_ID', help='Validate one unresolved investigation')
    parser.add_argument('--confirm', metavar='DRY_RUN_TOKEN')
    args = parser.parse_args()
    try:
        reports = load_reports(args.reports)
        if args.hold:
            result = record(args.hold, reports, args.confirm)
        else:
            if args.confirm:
                parser.error('Specify one --hold ID')
            tasks = index(review.read_queue(review.QUEUE), reports)
            result = dict(counts=batches.summary(list(tasks.values())), ready=[], already_recorded=[], missing=[])
            for key, task in tasks.items():
                if task['state'] == 'pending':
                    result['ready' if key in reports else 'missing'].append(key)
                elif key in reports:
                    result['already_recorded'].append(key)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
