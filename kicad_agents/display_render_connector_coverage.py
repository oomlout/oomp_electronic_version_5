"""Account for every connector ID, its model evidence, and the next display workflow."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

from kicad_agents.display_render import ROOT
from kicad_agents.display_render_probe import probe
from working_oomp_populate_display_render import apply_extras


# The rule applies to the physical article being illustrated. Mating halves,
# carrier strips, cables and board-side models are separate selections.
RULES = {
    'straight header': 'Check rows, pin count, female sockets versus pins, pitch, insulator and exposed lengths. Verify plating independently.',
    'extended header': 'Measure the extended pin and tail lengths. The standard straight header is a comparison model only.',
    'angled header': 'Verify bend, long/short mating length, row count and tails against the side view. A shared horizontal footprint leaves length open.',
    'OOBB header': 'Compare the project-specific retained and removed positions, row layout and orientation with the source model and assembly drawing.',
    'cable housing': 'Use the unfitted cable-side body. Check cavities, plugged positions, latch, ears, key, pitch and colour. Review existing Harwin/JST drawing-based assets.',
    'crimp contact': 'Show one loose contact. Check socket versus pin, mating spring, both crimp wings, wire gauge and exact plating. Distinguish loose and carrier-strip views.',
    'JST board connector': 'Match exact series, suffix, circuits, latch, entry direction, through-hole/SMT and mounting tabs. Compare with the mating cable housing.',
    'terminal block': 'Identify wire entry, screw access, pole count, pitch, body and fixed versus pluggable construction. Verify STEP availability and vendor geometry.',
    'free-hanging terminal': 'Check plug versus socket, keying, wire entry, screw access and mating pitch. Leave out PCB tails on a cable-side terminal.',
    'IDC box header': 'Check shroud, polarizing notch, pin one, row pitch and contact count against the exact IDC drawing.',
    'IC socket': 'Verify socket style, cavity count, row spacing, pin-one notch and contact profile. A DIP IC body is a different article.',
    'jumper shunt': 'Check pitch, open versus closed top and the conductive bridge joining two receptacles.',
    'board power jack': 'Verify plug dimensions, horizontal or vertical entry, switching contacts, mounting lugs and body outline.',
    'panel power jack': 'Review the existing DC-022B front/rear studio images, keyed barrel, nut and terminals using the custom model provenance.',
    'audio jack': 'Verify TRRS contact order/count, barrel diameter, opening direction, mount tabs and switching terminals.',
    'coin-cell holder': 'Check cell diameter, insertion direction, retaining spring and positive/negative contacts. Show the holder in the documented state.',
    'GNSS header': 'Check the two-row mating arrangement, pitch, board spacing, gender and mounting before selecting a model.',
    'memory-card socket': 'Verify card orientation, entry, latch or friction fit, detect switch, shell and terminal arrangement.',
    'USB A': 'Verify gender, receptacle orientation, number of ports/contact rows, tongue, shell tabs and mounting style.',
    'Micro USB': 'Check receptacle type, five signal contacts versus shield/mechanical pads, shell anchors and board seating.',
    'USB C': 'Check populated contact count, tongue, shell stakes, entry orientation and top/mid mount; pin counts alone do not define shell geometry.',
    'RF coax': 'Check series, gender, centre contact, shield and edge/SMT launch. Compare the exact drawing and PCB reference plane.',
    'RF cable assembly': 'Review both end fittings, genders, cable length and exit angles; a single board connector cannot represent an assembly.',
}
FAMILY_ROUTES = {
    'header_long': 'extended header', 'header_oobb': 'OOBB header', 'housing_contact': 'crimp contact',
    'easyc': 'JST board connector', 'jst': 'JST board connector', 'xh': 'JST board connector',
    'gnss_header': 'GNSS header', 'ic_socket': 'IC socket', 'idc_box_header': 'IDC box header',
    'jumper_shunt': 'jumper shunt', 'terminal_block': 'terminal block', 'audio_jack': 'audio jack',
    'coin_cell_holder': 'coin-cell holder', 'micro_sd': 'memory-card socket', 'micro_usb': 'Micro USB',
    'usb_a': 'USB A', 'usb_c': 'USB C', 'rf_cable_assembly': 'RF cable assembly',
    'sma': 'RF coax', 'u_fl': 'RF coax',
}


def route(family, construction):
    if family in {'header', 'jst_gh', 'jst_ph', 'jst_sh', 'jst_xh'}:
        if construction in ('housing', 'crimp'):
            return {'housing': 'cable housing', 'crimp': 'crimp contact'}[construction]
        if family == 'header':
            return 'angled header' if 'right_angle' in construction else 'straight header'
        return 'JST board connector'
    if family == 'dc_power_jack':
        return 'panel power jack' if construction == 'panel_mount' else 'board power jack'
    if family == 'terminal_block' and construction == 'free_hanging':
        return 'free-hanging terminal'
    return FAMILY_ROUTES.get(family, 'unclassified')


def audit():
    candidates = probe(['connector'], include_published=True)
    published = {r['id']: {} for r in candidates if r['state'] == 'studio files'}
    apply_extras(published)
    results = []
    for r in candidates:
        part_id = r['id']
        part = ROOT / 'parts' / part_id
        data = part / 'data'
        readme = (part / 'README.md').read_text(encoding='utf8') if (part / 'README.md').is_file() else ''
        workflow = route(r['family'], r['construction'] or '')
        legacy = [name for name in ('model_3d_render.png', 'model_3d_source.json', 'model_3d_source.yaml',
                                     'model_3d.step', 'model_3d_rear.png') if (data / name).is_file()]
        state = r['state']
        if state == 'studio files':
            meta = published[part_id].get('display_render', {})
            state = 'studio on page' if meta and all(meta[k] in readme for k in ('image', 'provenance')) else 'repair publication'
        if workflow == 'unclassified':
            state = 'classify new family'
        results.append(dict(id=part_id, family=r['family'], construction=r['construction'],
                            pitch_or_mount=r['pitch_or_mount'], workflow=workflow, state=state,
                            footprint=r['footprint'], models=r['models'], prepared_model=r['prepared_model'],
                            legacy_assets=legacy, legacy_image_on_page='data/model_3d_render.png' in readme,
                            local_drawing=r['local_drawing']))
    ids = [r['id'] for r in results]
    expected = {f.parent.name for f in (ROOT / 'parts_source').glob('electronic_connector_*/working.yaml')}
    if set(ids) != expected or len(ids) != len(expected):
        raise ValueError('Connector ledger is missing or duplicating catalogue IDs')
    return results


def write_report(rows, directory):
    directory.mkdir(parents=True, exist_ok=True)
    stem = 'connector_render_coverage'
    (directory / f'{stem}.json').write_text(json.dumps({'rules': RULES, 'parts': rows}, indent=2) + '\n', encoding='utf8')
    lines = ['# Connector render coverage', '',
             f'{len(rows)} exact connector IDs across {len({r["family"] for r in rows})} taxonomy families. '
             f'The [per-part ledger]({stem}.json) records each construction, workflow, footprint, installed model candidates, local drawing and existing display assets.', '',
             'An installed STEP is a candidate for inspection. A legacy image may already be a drawing-based studio render. '
             'Check its provenance and README before spending render time. Footprint board exports can include pads or a bare board. '
             'The studio count checks render metadata and page links.', '',
             '| Catalogue family | IDs | Studio on page | Prepared | Legacy image | Footprint STEP | Research / repair |',
             '| --- | ---: | ---: | ---: | ---: | ---: | ---: |']
    by_family = defaultdict(Counter)
    for row in rows:
        by_family[row['family']][row['state']] += 1
    for family, counts in sorted(by_family.items()):
        states = [counts[s] for s in ('studio on page', 'prepared', 'legacy image', 'footprint STEP')]
        lines.append(f'| {family} | {counts.total()} | ' + ' | '.join(map(str, states + [counts.total()-sum(states)])) + ' |')
    lines += ['', '## Construction checks', '', '| Workflow | IDs | Check |', '| --- | ---: | --- |']
    for workflow, count in sorted(Counter(r['workflow'] for r in rows).items()):
        lines.append(f'| {workflow} | {count} | {RULES.get(workflow, "Review new construction before rendering.")} |')
    (directory / f'{stem}.md').write_text('\n'.join(lines) + '\n', encoding='utf8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True, help='Directory for family summary and exact-ID JSON ledger')
    args = parser.parse_args()
    rows = audit()
    write_report(rows, args.output)
    print(len(rows), 'connector IDs;', dict(Counter(row['state'] for row in rows)))
    if any(row['workflow'] == 'unclassified' for row in rows):
        raise SystemExit('New connector family needs a construction rule; IDs are in the ledger.')


if __name__ == '__main__':
    main()
