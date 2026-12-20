"""Exercise model discovery for every connector family/construction pair without rendering or exporting CAD."""
import argparse
from collections import defaultdict
import json
from pathlib import Path

from PIL import Image

from kicad_agents.display_render import ROOT, STUDIO, digest
from kicad_agents.inspect_display_model import inspect
from working_oomp_populate_display_render import renderer_source_available


# A library lead may belong to a different vendor. It is explicitly identified
# as a comparison model, never automatically staged as an exact recipe.
COMPARISONS = {
    'easyc': 'Connector_JST.3dshapes/JST_GH_SM04B-GHS-TB_1x04-1MP_P1.25mm_Horizontal.step',
    'ic_socket': 'Package_DIP.3dshapes/DIP-14_W7.62mm_Socket.step',
    'idc_box_header': 'Connector_IDC.3dshapes/IDC-Header_2x05_P2.54mm_Vertical.step',
    'micro_sd': 'Connector_Card.3dshapes/microSD_HC_Hirose_DM3D-SF.step',
    'sma': 'Connector_Coaxial.3dshapes/SMA_Amphenol_132289_EdgeMount.step',
    'u_fl': 'Connector_Coaxial.3dshapes/U.FL_Hirose_U.FL-R-SMT-1_Vertical.step',
    'usb_c': 'Connector_USB.3dshapes/USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal.step',
}
COMPARISON_VARIANTS = {
    'ic_socket': '14_pin_7_62_mm', 'idc_box_header': '2_54_mm_pitch_through_hole_dual_row_10_pin',
    'micro_sd': 'friction_fit', 'usb_c': '16_pin',
}


def candidate(row):
    data = ROOT / 'parts' / row['id'] / 'data'
    if 'model_3d.step' in row['legacy_assets']:
        return 0, 'catalogue STEP', 'model_3d.step', data
    for entry in row['models']:
        if entry['installed_step']:
            return 1, 'footprint STEP', entry['installed_step'], None
    if row['family'] in COMPARISONS and COMPARISON_VARIANTS.get(row['family'], '') in row['id']:
        return 2, 'comparison only', COMPARISONS[row['family']], None
    return 3, 'exact geometry needs research', '', None


def inspect_groups(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row['family'], row['workflow']].append(row)
    for (family, workflow), group in sorted(groups.items()):
        # Prefer the shortest ID among equal routes for a simple first example.
        row = min(group, key=lambda r: (candidate(r)[0], len(r['id']), r['id']))
        _, how, filename, root = candidate(row)
        note = ''
        if filename:
            try:
                info = inspect(filename, root)
                shapes = info['roots']
                bounds = ' × '.join(f'{v:.2f}' for v in shapes[0]['bounds_mm']) if len(shapes) == 1 else ''
                guards = []
                if len(shapes) != 1:
                    guards.append('assembly transforms need review')
                if any(not s['valid'] for s in shapes):
                    guards.append('invalid root')
                if any('(no face colour)' in s['face_colours'] for s in shapes):
                    guards.append('requires explicit material assignment')
                note = f'{filename}; SHA-256 {info["sha256"]}; {len(shapes)} root(s)'
                if bounds:
                    note += f'; {bounds} mm overall'
                if guards:
                    note += '; ' + ', '.join(guards)
            except (FileNotFoundError, ValueError) as exc:
                note = f'{filename}; {exc}'
                how = 'model inspection needs review'
        elif 'model_3d_source.json' in row['legacy_assets']:
            data = ROOT / 'parts' / row['id'] / 'data'
            record = json.loads((data / 'model_3d_source.json').read_bytes())
            how = 'review existing procedural model'
            note = 'See model_3d_source.json and the drawing-based generator.'
            if record.get('part_id') == row['id'] and record.get('purpose') == 'display_only':
                views = record['views']
                matches = (digest(ROOT / record['model_source']) == record['model_sha256']
                           and digest(STUDIO) == record['studio_sha256']
                           and renderer_source_available(record['renderer_sha256'])
                           and views and all(digest(data / name) == details['sha256'] for name, details in views.items()))
                how = 'existing procedural views verified' if matches else 'procedural provenance needs review'
                note = f'{record["model_source"]}; checked generator, studio, renderer and {len(views)} view hashes.'
        else:
            note = 'No selected component STEP was found by this probe. Match an exact manufacturer outline or develop drawing-based display geometry.'
        if 'model_3d_render.png' in row['legacy_assets']:
            with Image.open(ROOT / 'parts' / row['id'] / 'data/model_3d_render.png') as image:
                image.load()
                note += f'; existing image decodes at {image.width} × {image.height} px'
        yield family, workflow, len(group), row['id'], how, note


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ledger', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--part', action='append', help='Inspect these exact IDs individually instead of one example per workflow')
    args = parser.parse_args()
    ledger = json.loads(args.ledger.read_bytes())
    lines = ['# Connector family model checks', '',
             'One real catalogue record per taxonomy family and construction workflow. The checks load the STEP through OpenCascade and decode an existing image where available. '
             'An available or loadable model still needs the package, electrical and appearance checks in the [family rules](connector_render_coverage.md). '
             'Dimensions below include terminals and mounting features. Comparison models are research leads.', '',
             '| Family / workflow | IDs | Example | Result |', '| --- | ---: | --- | --- |']
    batches = [ledger['parts']]
    if args.part:
        indexed = {r['id']: r for r in ledger['parts']}
        missing = set(args.part).difference(indexed)
        if missing:
            parser.error(f'Unknown connector IDs: {sorted(missing)}')
        batches = [[indexed[part]] for part in dict.fromkeys(args.part)]
        lines[2] = 'Model discovery and geometry checks for the explicitly selected connector IDs.'
    checked = 0
    for family, workflow, count, part, how, note in (check for batch in batches for check in inspect_groups(batch)):
        checked += count
        lines.append(f'| {family} / {workflow} | {count} | [{part.removeprefix("electronic_connector_")}](../parts/{part}/README.md) | **{how}**. {note} |')
        print(family, workflow, how, flush=True)
    if checked != sum(map(len, batches)):
        raise RuntimeError('Family checks do not reconcile with the exact-ID ledger')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text('\n'.join(lines) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
