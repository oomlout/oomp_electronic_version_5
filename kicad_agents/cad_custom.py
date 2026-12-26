"""Exact-ID custom CAD. YAML uses mm and component-side PCB coordinates by default."""
import argparse
from collections import Counter
import hashlib
import math
from pathlib import Path
import re

import yaml

from kicad_agents import kicad_sexpr as sx

ROOT = Path(__file__).resolve().parents[1]
LIB = 'OOMP_Custom'
TYPES = {'input', 'output', 'bidirectional', 'tri_state', 'passive', 'power_in',
         'power_out', 'open_collector', 'open_emitter', 'no_connect'}
KINDS = ('symbol', 'machine_solder', 'hand_solder')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def recipe(key, path=None):
    require(re.fullmatch('[a-z0-9_]+', key), 'Invalid CAD ID')
    path = path or ROOT / 'config/kicad_custom' / (key + '.yaml')
    spec = yaml.safe_load(path.read_bytes())
    require(spec['id'] == key and spec['evidence'].strip(), 'Wrong ID or missing evidence')
    require(not set(spec) - {'id', 'evidence', 'symbol', 'footprint'}, 'Unknown custom CAD field')
    return spec


def number(value):
    require(isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value),
            'Expected a finite millimetre value')
    return value


def pin_id(value):
    require(type(value) in (str, int) and re.fullmatch('[A-Za-z0-9_+.-]+', str(value)), 'Invalid pin number')
    return str(value)


def symbol(spec):
    """One rectangular unit. Each column runs top to bottom on the 100 mil grid."""
    data = spec['symbol']
    require(set(data) == {'reference', 'left', 'right'}, 'Expected reference and two pin lists')
    require(re.fullmatch('[A-Z]+', data['reference']), 'Invalid reference')
    sides = [data['left'], data['right']]
    rows = max(map(len, sides))
    require(rows, 'Empty symbol')
    name = spec['id']
    unit = ['symbol', sx.q(name + '_1_1')]
    seen = set()
    height = 2.54 * math.ceil((rows + 1) / 2)
    width = 2.54 * max(4, math.ceil(max(len(p[1]) for side in sides for p in side) * .55 + 1))
    unit.append(sx.parse(f'(rectangle (start {-width:g} {height:g}) (end {width:g} {-height:g}) '
                         '(stroke (width 0.254) (type default)) (fill (type background)))'))
    for side, pins in enumerate(sides):
        for i, (n, label, kind) in enumerate(pins):
            n = pin_id(n)
            require(n not in seen and kind in TYPES and isinstance(label, str) and label.strip(),
                    f'Invalid pin or repeated number {n}')
            seen.add(n)
            x = (1 if side else -1) * (width + 5.08)
            y = height - (i + 1) * 2.54
            pin = sx.parse(f'(pin {kind} line (at {x:g} {y:g} {180*side}) (length 5.08))')
            for field, value in [('name', label), ('number', n)]:
                pin.append([field, sx.q(value), sx.parse('(effects (font (size 1.27 1.27)))')])
            unit.append(pin)
    node = ['symbol', sx.q(name), ['pin_names', ['offset', '1.016']], ['in_bom', 'yes'], ['on_board', 'yes']]
    for prop, val, y in [('Reference', data['reference'], height + 2.54),
                         ('Value', name, -height - 2.54), ('Footprint', '', 0),
                         ('Datasheet', '', 0), ('Description', spec['evidence'], 0)]:
        hide = '(hide yes)' if not y else ''
        node.append(['property', sx.q(prop), sx.q(val), sx.parse(f'(at 0 {y:g} 0)'),
                     sx.parse(f'(effects (font (size 1.27 1.27)) {hide})')])
    node.append(unit)
    return node


def bounds(x, y, w, h):
    require(min(w, h) > 0, 'Non-positive dimensions')
    return x-w/2, y-h/2, x+w/2, y+h/2


def separate(a, b):
    return a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1]


def pin_one_dot(mark, sign, body, contacts, boxes):
    """Validate a filled dot in the drawing view, including its 0.10 mm stroke."""
    require(isinstance(mark, dict) and set(mark) == {'layer', 'dot'}, 'Expected pin_one layer and dot')
    layer = mark['layer']
    require(layer in ('F.Fab', 'F.SilkS'), 'Use F.Fab or F.SilkS')
    x, y, diameter = map(number, mark['dot'])
    x *= sign
    require(diameter > .10, 'Pin-one dot must be larger than its stroke')
    box = bounds(x, y, diameter, diameter)
    distances = [(math.hypot(x-u, y-v), n) for n, u, v in contacts]
    first = [distance for distance, n in distances if n == '1']
    require(len(first) == 1 and all(first[0] + 1e-6 < d for d, n in distances if n != '1'),
            'Pin-one mark must identify a unique nearest pad 1')
    if layer == 'F.SilkS':
        keepout = bounds(x, y, diameter + .4, diameter + .4)
        require(separate(box, body) and all(separate(keepout, b) for b in boxes),
                'Keep silkscreen dot outside body and over 0.20 mm from pads and holes')
    else:
        require(body[0] <= box[0] and body[1] <= box[1] and box[2] <= body[2] and box[3] <= body[3],
                'Place fabrication dot within body')
    end = round(x + (diameter - .10)/2, 6)
    return sx.parse(f'(fp_circle (center {x} {y}) (end {end} {y}) '
                    f'(stroke (width 0.1) (type solid)) (fill yes) (layer "{layer}"))'), box


def footprint(spec):
    """Explicit front copper, PTH, NPTH, oval slots, common terminals and EP paste windows."""
    data = spec['footprint']
    require(not set(data) - {'view', 'body', 'margin', 'pads', 'common', 'thermal',
                             'anchors', 'pin_one', 'smd_corner_radius', 'smd_mask_margin', 'smd_paste_sizes',
                             'evidence'}, 'Unknown footprint field')
    evidence = data.get('evidence', spec['evidence'])
    require(isinstance(evidence, str) and evidence.strip(), 'Missing footprint evidence')
    view = data['view']
    require(view in ('top', 'bottom'), 'Use top or bottom view')
    sign = -1 if view == 'bottom' else 1
    x, y, w, h = map(number, data['body'])
    body = bounds(sign*x, y, w, h)
    margin = number(data['margin'])
    require(margin > 0, 'Specify a positive courtyard margin')
    root = ['footprint', sx.q(spec['id']), ['version', '20241229'], ['generator', sx.q('oomp')],
            ['layer', sx.q('F.Cu')], ['descr', sx.q(evidence)]]
    used, boxes, contacts, plated = Counter(), [], [], False
    thermal = data.get('thermal')
    radius = number(data['smd_corner_radius']) if 'smd_corner_radius' in data else None
    mask_margin = number(data['smd_mask_margin']) if 'smd_mask_margin' in data else None
    require(radius is None or radius > 0, 'Corner radius must be positive')
    require(mask_margin is None or mask_margin >= 0, 'Mask margin must be nonnegative')
    # Some modules specify different reductions per axis. A KiCad pad margin
    # would reduce both axes equally. Match each land to a centred aperture.
    apertures = {}
    used_sizes = set()
    if 'smd_paste_sizes' in data:
        sizes = data['smd_paste_sizes']
        require(isinstance(sizes, list) and sizes and radius is None,
                'Expected paste sizes for rectangular SMD lands')
        for size in sizes:
            require(isinstance(size, list) and len(size) == 4, 'Expected copper and paste width and height')
            cw, ch, pw, ph = map(number, size)
            require(0 < pw <= cw and 0 < ph <= ch and (cw, ch) not in apertures,
                    'Duplicate copper size or invalid paste aperture')
            apertures[cw, ch] = pw, ph
    if thermal is not None:
        require(set(thermal) - {'mask_margin', 'mask_opening'} == {'number', 'drawing_pin', 'net', 'windows', 'coverage_percent'}
                and thermal['net'].strip() and thermal['windows'], 'Incomplete thermal mapping')
        require(not {'mask_margin', 'mask_opening'} <= thermal.keys(), 'Choose one EP mask definition')
        if 'mask_margin' in thermal:
            require(number(thermal['mask_margin']) >= 0, 'EP mask margin must be nonnegative')
        ep = pin_id(thermal['number'])
        pin_id(thermal['drawing_pin'])
    for row in data['pads']:
        # SMD may append "oval". Drilled pads append both finished hole dimensions.
        require(isinstance(row, list) and len(row) in (5, 6, 7), 'Invalid pad row')
        n, *values = row
        oval = len(row) == 6
        if oval:
            require(values.pop() == 'oval', 'Expected oval or two drill dimensions')
        x, y, w, h, *hole = map(number, values)
        x *= sign
        box = bounds(x, y, w, h)
        require(all(separate(box, b) for b in boxes), 'Touching or overlapping pad bounds')
        boxes.append(box)
        n = '' if n == '' else pin_id(n)
        if n:
            used[n] += 1
            contacts.append((n, x, y))
        if hole:
            dx, dy = hole
            require(min(hole) > 0 and ((w > dx and h > dy) if n else (w == dx and h == dy)),
                    'Missing annulus or incorrect NPTH size')
            plated |= bool(n)
            kind = 'thru_hole' if n else 'np_thru_hole'
            shape = 'rect' if n == '1' else 'circle' if w == h else 'oval'
            drill = f'(drill {dx})' if dx == dy else f'(drill oval {dx} {dy})'
            layers = '"*.Cu" "*.Mask"'
        else:
            require(n, 'Unnumbered copper pad')
            require(not oval or (w != h and not (thermal and n == ep)),
                    'Oval needs unequal axes and cannot be an exposed pad')
            kind, shape, drill = 'smd', 'oval' if oval else 'rect', ''
            layers = '"F.Cu" "F.Mask"'
            if apertures and not (thermal and n == ep):
                require(not oval and (w, h) in apertures, 'Missing rectangular SMD paste size')
                used_sizes.add((w, h))
                pw, ph = apertures[w, h]
                root.append(sx.parse(f'(pad "" smd rect (at {x} {y}) (size {pw} {ph}) (layers "F.Paste"))'))
            elif not thermal or n != ep:
                layers += ' "F.Paste"'
            else:
                # A solder-mask-defined PowerPAD may have different setbacks on each axis.
                # Keep exactly one numbered copper pad. Measure coverage on exposed metal.
                opening = thermal.get('mask_opening', [w, h])
                require(isinstance(opening, list) and len(opening) == 2, 'Invalid EP mask size')
                mw, mh = map(number, opening)
                if 'mask_opening' in thermal:
                    require(0 < mw < w and 0 < mh < h, 'EP mask must lie inside copper')
                    layers = '"F.Cu"'
                    root.append(sx.parse(f'(pad "" smd rect (at {x} {y}) (size {mw} {mh}) (layers "F.Mask"))'))
                    box = bounds(x, y, mw, mh)
                windows = []
                area = 0
                for window in thermal['windows']:
                    u, v, a, b, *corner = map(number, window)
                    require(not corner or (len(corner) == 1 and 0 < corner[0] <= min(a, b)/2),
                            'Invalid paste window corner radius')
                    u *= sign
                    rect = bounds(u, v, a, b)
                    require(box[0] <= rect[0] and box[1] <= rect[1] and rect[2] <= box[2] and rect[3] <= box[3]
                            and all(separate(rect, prior) for prior in windows), 'Invalid EP paste window')
                    windows.append(rect)
                    area += a*b - ((4-math.pi)*corner[0]**2 if corner else 0)
                    shape_paste = 'roundrect' if corner else 'rect'
                    ratio = f' (roundrect_rratio {corner[0]/min(a,b):.9g})' if corner else ''
                    root.append(sx.parse(f'(pad "" smd {shape_paste} (at {u} {v}) (size {a} {b}) '
                                         f'(layers "F.Paste"){ratio})'))
                require(abs(100*area/(mw*mh) - number(thermal['coverage_percent'])) <= .1, 'Check EP paste coverage')
        require(not (thermal and n == ep and hole), 'EP must be an SMD pad')
        extra = ''
        if not hole and radius is not None and not (thermal and n == ep):
            require(not oval and radius <= min(w, h)/2,
                    'Corner radius requires a compatible rectangular SMD pad')
            shape = 'roundrect'
            extra += f' (roundrect_rratio {radius/min(w, h):.9g})'
        mask = thermal.get('mask_margin', mask_margin) if thermal and n == ep else mask_margin
        if not hole and mask is not None and 'F.Mask' in layers:
            extra += f' (solder_mask_margin {mask:g})'
        root.append(sx.parse(f'(pad "{n}" {kind} {shape} (at {x} {y}) (size {w} {h}) {drill} (layers {layers}){extra})'))
    require(used_sizes == set(apertures), 'Unused SMD paste size')
    require(used and {n: c for n, c in used.items() if c > 1} ==
            {pin_id(k): v for k, v in data.get('common', {}).items()}, 'Declare exact shared pad counts')
    if thermal:
        require(used[ep] == 1, 'Expected exactly one exposed pad')
    # Only this explicit field can create isolated, soldered mechanical lands.
    for anchor in data.get('anchors', []):
        require(isinstance(anchor, list) and len(anchor) == 4, 'Expected anchor [x, y, width, height]')
        x, y, w, h = map(number, anchor)
        x *= sign
        box = bounds(x, y, w, h)
        require(all(separate(box, b) for b in boxes), 'Touching or overlapping anchor')
        boxes.append(box)
        root.append(sx.parse(f'(pad "" smd rect (at {x} {y}) (size {w} {h}) '
                             '(layers "F.Cu" "F.Mask" "F.Paste"))'))
    if 'pin_one' in data:
        dot, extent = pin_one_dot(data['pin_one'], sign, body, contacts, boxes)
        root.append(dot)
        boxes.append(extent)
    root.append(['attr', 'through_hole' if plated else 'smd'])
    all_boxes = [body] + boxes
    courtyard = [round(fn(b[i] for b in all_boxes) + delta, 6)
                 for i, (fn, delta) in enumerate([(min, -margin)]*2 + [(max, margin)]*2)]
    for layer, line, (x1, y1, x2, y2) in [('F.Fab', .1, body), ('F.CrtYd', .05, courtyard)]:
        root.append(sx.parse(f'(fp_rect (start {x1} {y1}) (end {x2} {y2}) '
                             f'(stroke (width {line} ) (type solid)) (fill no) (layer "{layer}"))'))
    for field, value, y in [('Reference', 'REF**', courtyard[1]-1), ('Value', spec['id'], courtyard[3]+1)]:
        root.append(['property', sx.q(field), sx.q(value), sx.parse(f'(at 0 {y:g})'), ['layer', sx.q('F.Fab')],
                     sx.parse('(effects (font (size 1 1) (thickness 0.15)))')])
    return root


def footprint_path(key, write=False):
    spec = recipe(key)
    path = ROOT / 'source_file/kicad_library' / (LIB + '.pretty') / (key + '.kicad_mod')
    content = sx.document(footprint(spec))
    if write:
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(content.encode())
    require(path.read_text(encoding='utf8') == content, f'{key}: stale custom master')
    return path


def research_directory(worker=None):
    """Separate concurrent drafts while preserving single-review paths."""
    if worker is None:
        return ROOT / 'tmp/cad_research'
    require(type(worker) is int and 1 <= worker <= 20, 'Worker must be 1 to 20')
    return ROOT / 'tmp/cad_swarm' / f'agent_{worker:02d}'


def preview(spec, worker=None):
    """Plot a draft with native KiCad without registering or publishing a master."""
    from kicad_agents.kicad_cli import find_kicad_cli
    from kicad_agents.kicad_render_action import render_footprint
    key = spec['id']
    require(re.fullmatch('[a-z0-9_]+', key) and 'footprint' in spec, 'Expected a footprint draft')
    fp = footprint(spec)
    if 'symbol' in spec:
        pins = {sx.value(p, 'number') for unit in sx.children(symbol(spec), 'symbol')
                for p in sx.children(unit, 'pin')}
        pads = {str(p[1]) for p in sx.children(fp, 'pad') if p[1]}
        require(pads == pins, f'Unmatched numbers {pads ^ pins}')
    content = sx.document(fp).encode()
    dest = research_directory(worker) / 'previews' / hashlib.sha256(content).hexdigest()[:16]
    dest.mkdir(parents=True, exist_ok=True)
    draft = dest / (key + '.kicad_mod')
    draft.write_bytes(content)
    return render_footprint(find_kicad_cli(), dest, draft, 'draft', key, True)


def check(key, selections, masters):
    """A custom source is local to one reviewed row. Validate electrical numbers before emitting assets."""
    custom = [selections.get(k) for k in KINDS if (selections.get(k) or '').startswith(LIB + ':')]
    if not custom:
        return
    from working_oomp_populate_kicad_reviewed import reviewed_masters
    row = reviewed_masters().get(key, {})
    if not row:
        from working_oomp_populate_kicad_decisions import SYMBOL_RECIPES, decisions
        partial = decisions().get(key, {})
        if (key in SYMBOL_RECIPES and partial.get('decision') == 'partial_approved'
                and partial['symbol'] == LIB + ':' + key
                and not partial['machine_solder'] and not partial['hand_solder']):
            row = partial
    require(set(custom) == {LIB + ':' + key} and selections.get('allow_project_fallback') is False and
            all(row.get(k) == selections.get(k) for k in KINDS), 'Unregistered custom CAD selection')
    spec = recipe(key)
    require(('symbol' in spec) == (row['symbol'] in custom) and
            ('footprint' in spec) == any(row[k] in custom for k in KINDS[1:]),
            'Recipe and registered custom assets disagree')
    sym = masters.symbol(row['symbol'])
    pins = {sx.value(p, 'number'): p for u in sx.children(sym, 'symbol') for p in sx.children(u, 'pin')}
    for source in filter(bool, (row['machine_solder'], row['hand_solder'])):
        fp = sx.parse(masters.footprint_path(source).read_text(encoding='utf8'))
        pads = {str(p[1]) for p in sx.children(fp, 'pad') if p[1]}
        require(pads == set(pins), f'{key}: unmatched numbers {pads ^ set(pins)}')
    thermal = spec.get('footprint', {}).get('thermal')
    if thermal:
        pin = pins[pin_id(thermal['number'])]
        require(sx.value(pin, 'name') == thermal['net'] and pin[1] in ('power_in', 'passive'),
                'Check exposed pad net and electrical type')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('id')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--write', action='store_true', help='Materialize this exact footprint master')
    mode.add_argument('--preview', type=Path, metavar='DRAFT.yaml', help='Plot a draft in tmp only')
    parser.add_argument('--worker', type=int, choices=range(1, 21), help='Isolate a swarm preview')
    args = parser.parse_args()
    if args.worker is not None and not args.preview:
        parser.error('--worker requires --preview')
    spec = recipe(args.id, args.preview)
    if args.preview:
        print(preview(spec, args.worker))
    else:
        if 'symbol' in spec:
            print(sx.document(symbol(spec)))
        if 'footprint' in spec:
            print(footprint_path(args.id, args.write))

