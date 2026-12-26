"""Validate and record one reviewed retry outcome. Dry run unless --save is supplied."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import tempfile

from kicad_agents import cad_batches, cad_review as review, kicad_sexpr as sx

B1_RECHECK_IDS = frozenset({
    'electronic_ic_power_management_buck_converter_vssop_10_texas_instruments_tps62000dgsr',
    'electronic_sensor_accelerometer_lga_14_analog_devices_adxl345',
    'electronic_sensor_pressure_temperature_lga_10_bosch_bmp388',
    'electronic_sensor_gnss_module_quectel_l86_m33',
    'electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_16_pin_jst_bm16b_srss_tb',
})


def check_recheck_scope(row, recheck_b1):
    if recheck_b1:
        if row['id'] not in B1_RECHECK_IDS or row['status'] != 'blocked':
            raise ValueError('--recheck-b1 requires one of the five blocked B1 IDs')
    elif row['status'] != 'open':
        raise ValueError('Expected an open retry row')


def check_previews(directory):
    from kicad_agents import kicad_render_action as renderer
    output = directory / 'data/kicad'
    stamp = json.loads((output / 'render_inputs.json').read_bytes())
    inputs = ((output / 'manifest.json').read_bytes() + Path(renderer.__file__).read_bytes() +
              '\n'.join(sorted(renderer.unavailable_intake_models(directory))).encode())
    if stamp['source_sha256'] != hashlib.sha256(inputs).hexdigest() or 'contact_sheet.png' not in stamp['outputs']:
        raise ValueError('Render and inspect the KiCad preview first')
    for name, expected in stamp['outputs'].items():
        path = (output / name).resolve()
        if not path.is_relative_to(output.resolve()) or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError('Stale KiCad preview')


def capture(row, directory, status, evidence, *, recheck_b1=False, recheck_batch=None, release_held=False,
            complete_symbol=False):
    """Use generated files for selections and numbers, never a proposed mapping."""
    if complete_symbol:
        from working_oomp_populate_kicad_reviewed import PROMOTED_SYMBOL_HASHES
        entry = cad_batches.assignments().get(row['id'])
        if (release_held or recheck_b1 or recheck_batch is not None or not entry
                or row['id'] not in PROMOTED_SYMBOL_HASHES or row['status'] != 'partial_approved'
                or row['symbol'] != 'OOMP_Custom:' + row['id'] or status != 'complete'
                or row['machine_solder'] or row['hand_solder']
                or ' Previous review: ' + cad_batches.marker(entry['batch']) not in row['result_evidence']
                or evidence.strip() in row['result_evidence']):
            raise ValueError('Expected new footprint evidence for an approved symbol')
    elif release_held:
        entry = cad_batches.assignments().get(row['id'])
        if (recheck_b1 or recheck_batch is not None or not entry or row['status'] != 'blocked'
                or not row['result_evidence'].startswith(cad_batches.marker(entry['batch']))
                or status not in ('complete', 'partial_approved')):
            raise ValueError('Expected a reviewed post-B1 hold and a new CAD release')
        if evidence.strip() in row['result_evidence']:
            raise ValueError('Supply new evidence resolving the hold')
    elif recheck_batch is not None:
        if recheck_b1:
            raise ValueError('Choose one review scope')
        cad_batches.check_scope(row, recheck_batch)
    else:
        check_recheck_scope(row, recheck_b1)
    if not evidence.strip() or '\n' in evidence or '\r' in evidence:
        raise ValueError('Expected one line of new review evidence')
    if cad_batches.PASS in evidence or 'Previous review:' in evidence:
        raise ValueError('Supply only new evidence. The recorder adds review history.')
    if recheck_batch is not None:
        if evidence.strip() == cad_batches.latest(row).strip():
            raise ValueError('Record fresh findings for this pass')
        evidence = cad_batches.marker(recheck_batch) + evidence.strip()
    output = directory / 'data/kicad'
    manifest = json.loads((output / 'manifest.json').read_bytes())
    if complete_symbol:
        symbols = [a for a in manifest['assets'] if a['kind'] == 'symbol']
        if (manifest['status'] != 'complete' or len(symbols) != 1
                or symbols[0]['source_sha256'] != PROMOTED_SYMBOL_HASHES[row['id']]):
            raise ValueError('Original approved symbol master changed')
    result = {**row, 'status': status, 'result_evidence': evidence.strip() +
              ' Previous review: ' + row['result_evidence'], 'generated_symbol_pins': '',
              'machine_pad_numbers': '', **dict.fromkeys(review.KINDS, '')}
    pins, variants = [], {}
    for asset in manifest['assets']:
        kind = asset['kind']
        path = (output / asset['file']).resolve()
        if kind not in review.KINDS or not path.is_relative_to(output.resolve()):
            raise ValueError('Unexpected asset or path')
        node = sx.parse(path.read_text(encoding='utf8'))
        result[kind] = asset['source']
        if kind == 'symbol':
            sym, = sx.children(node, 'symbol')
            if sym[1] != row['id']:
                raise ValueError('Wrong symbol ID')
            if status == 'complete' and sx.property_value(sym, 'Footprint') != 'OOMP_MachineSolder:' + row['id']:
                raise ValueError('Wrong machine footprint link')
            pins = [(sx.value(p, 'number'), sx.value(p, 'name') or p[1])
                    for unit in sx.children(sym, 'symbol') for p in sx.children(unit, 'pin')]
            result['generated_symbol_pins'] = ' '.join(f'{n}={label}' for n, label in pins)
        else:
            if node[1] != row['id']:
                raise ValueError('Wrong footprint ID')
            variants[kind] = [str(p[1]) for p in sx.children(node, 'pad') if p[1]]
    result['machine_pad_numbers'] = ' '.join(variants.get('machine_solder', []))
    if complete_symbol and (result['generated_symbol_pins'] != row['generated_symbol_pins']
                            or result['symbol'] != row['symbol'] or result['machine_solder'] != row['symbol']
                            or result['hand_solder']):
        raise ValueError('Changed approved pins or unexpected footprint')
    if status == 'complete':
        numbers = {n for n, _ in pins}
        if not numbers or 'machine_solder' not in variants or any(set(v) != numbers for v in variants.values()):
            raise ValueError('Incomplete or mismatched pin and pad numbers. Check all physical contacts.')
    if status in ('partial_approved', 'complete'):
        if release_held and (not any(result[k] for k in review.KINDS)
                             or any(row[k] and row[k] != result[k] for k in review.KINDS)):
            raise ValueError('Release requires CAD and must preserve previously retained masters')
        check_previews(directory)
    if status == 'blocked' and any(result[k] != row[k] for k in review.KINDS):
        raise ValueError('Cannot change retained selections when recording a blocker')
    return result


def save(path, snapshot, rows):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        staged = Path(temp.name)
        temp.write(stream.getvalue().encode('utf-8-sig'))
    try:
        if review.read_queue(staged) != rows or path.read_bytes() != snapshot:
            raise ValueError('Queue changed during review. Reread and retry.')
        staged.replace(path)
    finally:
        staged.unlink(missing_ok=True)


def continuation(rows, retry_ids):
    """Describe the saved queue in retry order, even at a checkpoint boundary."""
    open_ids = {row['id'] for row in rows if row['status'] == 'open'}
    remaining = [key for key in retry_ids if key in open_ids]
    if not remaining:
        return 'No open retries. Run python -B -X utf8 -m kicad_agents.cad_review --verify and then --retry.'
    return (f'Open retries {len(remaining)} | Next ID {remaining[0]}\n'
            'For a continuous retry, continue with python -B -X utf8 -m kicad_agents.cad_review --next 1')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('id')
    parser.add_argument('status', choices=['complete', 'partial_approved', 'blocked', 'not_applicable'])
    parser.add_argument('evidence', help='Citation, mapping, fit, tests and remaining issues')
    parser.add_argument('--save', action='store_true')
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument('--recheck-b1', action='store_true', help='Review one of the five explicitly authorised blocked B1 IDs')
    scope.add_argument('--release-held', action='store_true', help='Release one evidenced post-B1 hold with its history')
    scope.add_argument('--complete-symbol', action='store_true', help='Pair an unchanged reviewed symbol with its verified footprint')
    scope.add_argument('--recheck-batch', choices=cad_batches.ORDER, help='Record one blocked ID in the post-B1 pass')
    args = parser.parse_args()
    snapshot = review.QUEUE.read_bytes()
    rows = review.read_queue(review.QUEUE)
    retry_ids = [task['id'] for task in review.retry_rows(rows, review.RETRY)]
    if args.id not in retry_ids:
        parser.error('Outside the retry list')
    idx = next(i for i, r in enumerate(rows) if r['id'] == args.id)
    directory = review.ROOT / 'parts' / args.id
    source = review.load_yaml(review.ROOT / 'parts_source' / args.id / 'working.yaml')
    try:
        rows[idx] = capture(rows[idx], directory, args.status, args.evidence,
                            recheck_b1=args.recheck_b1, recheck_batch=args.recheck_batch,
                            release_held=args.release_held, complete_symbol=args.complete_symbol)
        if args.recheck_batch:
            remaining = [r for r in cad_batches.work(rows) if r['state'] == 'pending']
    except ValueError as error:
        parser.error(str(error))
    issues = review.verify(rows[idx], directory, source, review.cad.Masters(),
                           review.cad.project_candidates(directory.parent), review.reviewed_masters())
    if issues:
        parser.error(' | '.join(issues))
    if args.save:
        save(review.QUEUE, snapshot, rows)
    print('Saved' if args.save else 'Dry run', args.status, args.id,
          rows[idx]['generated_symbol_pins'], rows[idx]['machine_pad_numbers'])
    if args.save and args.recheck_batch:
        print(f'Pending post-B1: {len(remaining)} | Next: ' +
              (remaining[0]['id'] if remaining else 'run cad_review --verify'))
    elif args.save:
        print(continuation(rows, retry_ids))


if __name__ == '__main__':
    main()

