"""Exact-ID custom CAD. YAML uses mm and component-side PCB coordinates by default."""
import argparse
from collections import Counter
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


def recipe(key):
    require(re.fullmatch('[a-z0-9_]+', key), 'Invalid CAD ID')
    spec = yaml.safe_load((ROOT / 'config/kicad_custom' / (key + '.yaml')).read_bytes())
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


def footprint(spec):
    """Explicit front copper, PTH, NPTH, oval slots, common terminals and EP paste windows."""
    data = spec['footprint']
    require(not set(data) - {'view', 'body', 'margin', 'pads', 'common', 'thermal'}, 'Unknown footprint field')
    view = data['view']
    require(view in ('top', 'bottom'), 'Use top or bottom view')
    sign = -1 if view == 'bottom' else 1
    x, y, w, h = map(number, data['body'])
    body = bounds(sign*x, y, w, h)
    margin = number(data['margin'])
    require(margin > 0, 'Specify a positive courtyard margin')
    root = ['footprint', sx.q(spec['id']), ['version', '20241229'], ['generator', sx.q('oomp')],
            ['layer', sx.q('F.Cu')], ['descr', sx.q(spec['evidence'])]]
    used, boxes, plated = Counter(), [], False
    thermal = data.get('thermal')
    if thermal is not None:
        require(set(thermal) == {'number', 'drawing_pin', 'net', 'windows', 'coverage_percent'}
                and thermal['net'].strip() and thermal['windows'], 'Incomplete thermal mapping')
        ep = pin_id(thermal['number'])
        pin_id(thermal['drawing_pin'])
    for row in data['pads']:
        # [number, x, y, width, height] plus finished hole X/Y for drilled pads.
        n, *values = row
        x, y, w, h, *hole = map(number, values)
        x *= sign
        box = bounds(x, y, w, h)
        require(all(separate(box, b) for b in boxes), 'Touching or overlapping pad bounds')
        boxes.append(box)
        n = '' if n == '' else pin_id(n)
        if n:
            used[n] += 1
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
            kind, shape, drill = 'smd', 'rect', ''
            layers = '"F.Cu" "F.Mask"'
            if not thermal or n != ep:
                layers += ' "F.Paste"'
            else:
                windows = []
                area = 0
                for window in thermal['windows']:
                    u, v, a, b = map(number, window)
                    u *= sign
                    rect = bounds(u, v, a, b)
                    require(box[0] <= rect[0] and box[1] <= rect[1] and rect[2] <= box[2] and rect[3] <= box[3]
                            and all(separate(rect, prior) for prior in windows), 'Invalid EP paste window')
                    windows.append(rect)
                    area += a*b
                    root.append(sx.parse(f'(pad "" smd rect (at {u} {v}) (size {a} {b}) (layers "F.Paste"))'))
                require(abs(100*area/(w*h) - number(thermal['coverage_percent'])) <= .1, 'Check EP paste coverage')
        require(not (thermal and n == ep and hole), 'EP must be an SMD pad')
        root.append(sx.parse(f'(pad "{n}" {kind} {shape} (at {x} {y}) (size {w} {h}) {drill} (layers {layers}))'))
    require(used and {n: c for n, c in used.items() if c > 1} ==
            {pin_id(k): v for k, v in data.get('common', {}).items()}, 'Declare exact shared pad counts')
    if thermal:
        require(used[ep] == 1, 'Expected exactly one exposed pad')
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


def check(key, selections, masters):
    """A custom source is local to one reviewed row. Validate electrical numbers before emitting assets."""
    custom = [selections.get(k) for k in KINDS if (selections.get(k) or '').startswith(LIB + ':')]
    if not custom:
        return
    from working_oomp_populate_kicad_reviewed import reviewed_masters
    row = reviewed_masters().get(key, {})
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
    parser.add_argument('--write', action='store_true', help='Materialize this exact footprint master')
    args = parser.parse_args()
    spec = recipe(args.id)
    if 'symbol' in spec:
        print(sx.document(symbol(spec)))
    if 'footprint' in spec:
        print(footprint_path(args.id, args.write))

