"""Resume the post-B1 review from live evidence. This command never changes the queue."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path

from kicad_agents import cad_review as review

BATCHES = review.ROOT / 'queue/terra_cad_blocker_batches.csv'
# Freeze only membership and order. Updating notes must never grant more write scope.
MEMBERSHIP = '74191e3b411ed6e4a26035026ce5b9eb7fed0bd0c86a108b1e5cf573401c6929'
ORDER = 'B2 B3 C3 D1 D2 D3 D4 D5 E1 E2 E3 E4 C1 C2 A1 A2 A3 F1 F2 F3 G1 G2 G3'.split()
PASS = 'CAD post-B1 v1'


def marker(batch):
    return f'[{PASS} {batch}] '


def assignments(path=BATCHES):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        items = list(csv.DictReader(stream))
    pairs = ''.join(f"{r['batch']} {r['id']}\n" for r in items)
    if hashlib.sha256(pairs.encode()).hexdigest() != MEMBERSHIP:
        raise ValueError('Changed blocker assignments. Reconcile the original batch IDs before review.')
    return {r['id']: r for r in items if r['batch'] != 'B1'}


def pending(row, batch):
    return row['status'] == 'blocked' and marker(batch) not in row['result_evidence']


def check_scope(row, batch):
    entry = assignments().get(row['id'])
    if batch not in ORDER or not entry or entry['batch'] != batch:
        raise ValueError('ID outside requested post-B1 batch')
    if not pending(row, batch):
        raise ValueError('Requires a blocked ID not yet recorded in this pass')


def work(rows, batch=None):
    tasks = {r['id']: r for r in review.retry_rows(rows, review.RETRY)}
    entries = assignments()
    if not entries.keys() <= tasks.keys():
        raise ValueError('Batch ID missing from retry queue')
    result = []
    for name in ORDER:
        for key, entry in entries.items():
            if entry['batch'] != name or (batch and name != batch):
                continue
            row = tasks[key]
            if entry['route'] != row['route'] or not entry['next_action'].strip():
                raise ValueError(f'Check batch instructions for {key}')
            state = ('pending' if pending(row, name) else
                     'held' if row['status'] == 'blocked' else row['status'])
            result.append(dict(batch=name, state=state, action=entry['next_action'], **row))
    return result


def summary(items):
    counts = Counter(r['state'] for r in items)
    return dict(total=len(items), pending=counts.pop('pending', 0), held=counts.pop('held', 0), **counts)


def latest(row):
    return row['result_evidence'].split(' Previous review: ', 1)[0]


def brief(row):
    return {k: row[k] for k in ('batch', 'state', 'id', 'route', 'action', 'edit_start')}


def dossier(row):
    """Keep original hints distinct from live selections and purchaser evidence."""
    key = row['id']
    path = review.ROOT / 'parts_source' / key / 'working.yaml'
    source = review.load_yaml(path)
    fields = ('manufacturer', 'part_number_manufacturer', 'manufacturers', 'part_number_lcsc',
              'part_number_jlcpcb', 'product_url', 'datasheet_url', 'dimensions_mm', 'pins', 'kicad')
    hints = ('mpn', 'lcsc', 'product_url', 'datasheet_url', 'local_pdf', 'source_evidence',
             'project_symbol_history', 'project_footprint_history', 'next_check')
    return dict(**brief(row), latest_review=latest(row), retained={k: row[k] for k in review.KINDS},
                source_path=path.relative_to(review.ROOT).as_posix(),
                source={k: source[k] for k in fields if k in source},
                prior_hints={k: row[k] for k in hints if row[k]})


def order_leads(items, path):
    """Join exact identifiers only. Return row references, never other purchase details."""
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        fields = {s.strip().lower(): s for s in reader.fieldnames or []}
        names = {'id': ('id', 'oomp_id'), 'mpn': ('mpn', 'manufacturer part number', 'mfr. part #'),
                 'lcsc': ('lcsc', 'lcsc part number', 'lcsc part #')}
        columns = {k: [fields[n] for n in options if n in fields] for k, options in names.items()}
        if not any(columns.values()):
            raise ValueError('Expected UTF-8 CSV with an id, mpn or lcsc column')
        orders = [(reader.line_num, {k: {(r[c] or '').strip().casefold() for c in cols} - {''}
                                     for k, cols in columns.items()}) for r in reader]
    for item in items:
        src = review.load_yaml(review.ROOT / 'parts_source' / item['id'] / 'working.yaml')
        values = {'id': [item['id']], 'mpn': [item['mpn'], src.get('part_number_manufacturer')],
                  'lcsc': [item['lcsc'], src.get('part_number_lcsc')]}
        values = {k: {str(v).strip().casefold() for v in vs if v} - {'', '-', 'unknown', 'generic', 'n/a'}
                  for k, vs in values.items()}
        for line, record in orders:
            matching = [k for k, vs in values.items() if vs & record[k]]
            if matching:
                conflicts = [k for k, vs in values.items() if vs and record[k] - vs]
                yield dict(id=item['id'], line=line, matches=matching, conflicts=conflicts)


def research_shards(items, workers):
    """Freeze this result before dispatch. It grants no permission to change a status."""
    if type(workers) is not int or not 1 <= workers <= 20:
        raise ValueError('Expected 1 to 20 workers')
    requests = [dict(**brief(r), evidence=latest(r)) for r in items if r['state'] in ('pending', 'held')]
    if len({r['id'] for r in requests}) != len(requests):
        raise ValueError('Duplicate review ID')
    # Keep adjacent package families together, with a difference of at most one ID.
    size, remainder = divmod(len(requests), workers)
    start = 0
    result = {}
    for n in range(1, min(workers, len(requests)) + 1):
        end = start + size + int(n <= remainder)
        result[f'agent_{n:02d}'] = requests[start:end]
        start = end
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch', choices=ORDER)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--next', type=int, metavar='N')
    modes.add_argument('--id')
    modes.add_argument('--orders', type=Path, help='Match a local BOM or order CSV by exact identifiers')
    modes.add_argument('--requests', action='store_true', help='List pending and still-held evidence requests')
    modes.add_argument('--swarm', type=int, metavar='N', help='Split evidence requests among 1 to 20 researchers')
    args = parser.parse_args()
    try:
        items = work(review.read_queue(review.QUEUE), args.batch)
        result = {'counts': summary(items)}
        if args.next is not None:
            if args.next < 1:
                parser.error('Use a positive --next count')
            result['next'] = [brief(r) for r in items if r['state'] == 'pending'][:args.next]
        elif args.id:
            row = next((r for r in items if r['id'] == args.id), None)
            if not row:
                parser.error('ID outside scope')
            result['part'] = dossier(row)
        elif args.orders:
            result['order_leads'] = list(order_leads(items, args.orders))
        elif args.swarm is not None:
            result['research_only'] = research_shards(items, args.swarm)
        elif args.requests:
            result['requests'] = [dict(**brief(r), mpn=r['mpn'], lcsc=r['lcsc'], evidence=latest(r))
                                  for r in items if r['state'] in ('pending', 'held')]
        else:
            result['batches'] = {b: summary([r for r in items if r['batch'] == b])
                                 for b in ORDER if not args.batch or b == args.batch}
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    except (OSError, ValueError, KeyError, csv.Error) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
