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
    require(isinstance(mark, dict) and set(mark) - {'pad'} == {'layer', 'dot'}, 'Expected pin_one layer and dot')
    origin = mark.get('pad', '1')
    # Letter-indexed packages such as MiCS-5524 start at A and have no pad 1.
    alphabetic = origin == 'A' and all(re.fullmatch('[A-Z]', n) for n, _, _ in contacts)
    if origin == 'vacant_A1':
        # A111 has an index at the missing ball. Infer it only for the
        # proximity check, never add a pad to the physical contact list.
        grid = {n: (u, v) for n, u, v in contacts}
        require(len(grid) == len(contacts) and 'A1' not in grid and
                {'A2', 'B1', 'B2'} <= grid.keys(), 'Expected a vacant A1 corner')
        u, v = grid['B1'][0], grid['A2'][1]
        require(grid['B2'] == (grid['A2'][0], grid['B1'][1]) and
                grid['A2'][0] > u and grid['B1'][1] > v and
                all(a >= u and b >= v for a, b in grid.values()),
                'Expected an upper-left rectangular A1 grid')
        contacts = [*contacts, ('A1', u, v)]
        origin = 'A1'
    require(origin in ('1', 'A1') or alphabetic, 'Expected pin 1, ball A1 or lettered pad A')
    layer = mark['layer']
    require(layer in ('F.Fab', 'F.SilkS'), 'Use F.Fab or F.SilkS')
    x, y, diameter = map(number, mark['dot'])
    x *= sign
    require(diameter > .10, 'Pin-one dot must be larger than its stroke')
    box = bounds(x, y, diameter, diameter)
    distances = [(math.hypot(x-u, y-v), n) for n, u, v in contacts]
    first = [distance for distance, n in distances if n == origin]
    require(len(first) == 1 and all(first[0] + 1e-6 < d for d, n in distances if n != origin),
            f'Pin-one mark must identify a unique nearest pad {origin}')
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


def clear_of_cut(box, cut, other):
    """A 45-degree chamfer must separate the entire opposing bounding box."""
    if not cut:
        return False
    depth, corners = cut
    for corner in corners:
        x = box[0] - other[2] if corner.endswith('left') else other[0] - box[2]
        y = box[1] - other[3] if corner.startswith('top') else other[1] - box[3]
        if x + y + depth > 1e-6:
            return True
    return False


def acoustic_port(data, root, boxes, contacts, used, body):
    """MEMS ground annulus around a clear NPTH, with four segmented paste openings."""
    port = data['acoustic_port']
    require(data['view'] == 'top' and not set(data) - {
        'view', 'body', 'margin', 'pads', 'pin_one', 'evidence', 'acoustic_port', 'smd_paste_sizes'}
        and all(len(row) in (5, 6) for row in data['pads']),
        'Acoustic port needs simple top-view SMD lands')
    require(isinstance(port, dict) and set(port) - {'paste_inner', 'paste_outer', 'paste_axes'} == {
        'ground', 'x', 'y', 'hole', 'inner', 'outer', 'paste_gap'}, 'Invalid acoustic port fields')
    n = pin_id(port['ground'])
    x, y, hole, inner, outer, gap = (number(port[k]) for k in
                                    ('x', 'y', 'hole', 'inner', 'outer', 'paste_gap'))
    require(n not in used and 0 < hole < inner < outer and 0 < gap < inner / math.sqrt(2),
            'Invalid acoustic hole, ground ring or paste gap')
    paste_inner = number(port.get('paste_inner', inner))
    paste_outer = number(port.get('paste_outer', outer))
    axes = port.get('paste_axes', 'diagonal')
    require(inner <= paste_inner < min(outer, paste_outer) and axes in ('diagonal', 'orthogonal'),
            'Acoustic stencil must overlap the ground ring, clear the port and specify supported gap axes')
    # ADMP401 Fig. 5 specifies overprint. Check its clearance separately
    # from the copper geometry, which must retain the land drawing diameter.
    envelope = max(outer, paste_outer)
    box = bounds(x, y, envelope, envelope)
    require(body[0] <= box[0] and body[1] <= box[1] and box[2] <= body[2] and box[3] <= body[3]
            and all(separate(box, b) for b in boxes), 'Acoustic port outside body or overlapping a land')
    boxes.append(box)
    contacts.append((n, x, y))
    used[n] += 1
    radius, width = (outer + inner)/4, (outer - inner)/2
    # Keep KiCad's custom pad anchor entirely inside the copper ring.
    root.append(sx.parse(f'(pad "{n}" smd custom (at {x} {y + radius}) (size {width} {width}) '
                         '(layers "F.Cu" "F.Mask") (zone_connect 0) '
                         '(options (clearance outline) (anchor circle)) (primitives '
                         f'(gr_circle (center 0 {-radius}) (end {radius} {-radius}) '
                         f'(width {width}) (fill no))))'))
    root.append(sx.parse(f'(pad "" np_thru_hole circle (at {x} {y}) (size {hole} {hole}) '
                         f'(drill {hole}) (layers "*.Cu" "*.Mask"))'))
    # Clip both arcs to the same straight slot edges, 24 chords per quadrant.
    for quadrant in range(4):
        points = []
        for diameter, direction in ((paste_outer, 1), (paste_inner, -1)):
            span = math.pi/4 - math.asin(gap / diameter)
            for i in range(-12, 13):
                a = quadrant*math.pi/2 + direction*span*i/12
                if axes == 'orthogonal':
                    a += math.pi/4
                px, py = x + diameter/2*math.cos(a), y + diameter/2*math.sin(a)
                points.append(f'(xy {px:.6f} {py:.6f})')
        root.append(sx.parse(f'(fp_poly (pts {" ".join(points)}) (stroke (width 0) (type solid)) '
                             '(fill yes) (layer "F.Paste"))'))


def footprint(spec):
    """Explicit front copper, PTH, NPTH, oval slots, common terminals and EP paste windows."""
    data = spec['footprint']
    require(not set(data) - {'view', 'body', 'margin', 'pads', 'common', 'thermal',
                             'anchors', 'pin_one', 'contact_disc', 'acoustic_port', 'smd_extensions', 'smd_triangles', 'smd_chamfers', 'smd_no_paste', 'smd_defined', 'smd_paste_windows', 'smd_corner_radius', 'smd_mask_margin', 'smd_paste_sizes', 'paste_outset_x', 'paste_offset_y',
                             'round_body', 'smd_rotation_degrees', 'front_copper_keepout', 'outer_copper_keepout', 'round_lga_paste', 'edge_mirror_pin', 'castellated_stencil', 'perimeter_stencil', 'lga_stencil', 'lga_inner_trim', 'evidence'}, 'Unknown footprint field')
    evidence = data.get('evidence', spec['evidence'])
    require(isinstance(evidence, str) and evidence.strip(), 'Missing footprint evidence')
    round_lga = None
    if 'round_lga_paste' in data:
        round_lga = number(data['round_lga_paste'])
        require(round_lga > 0 and not set(data) - {
            'view', 'body', 'margin', 'pads', 'pin_one', 'round_lga_paste',
            'outer_copper_keepout', 'front_copper_keepout', 'evidence'},
            'Expected simple circular LGA lands and positive stencil diameter')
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
    # An exposed circular PCB contact under a coin cell must never receive paste.
    disc = pin_id(data['contact_disc']) if 'contact_disc' in data else None
    if disc is not None:
        require(not thermal and 'smd_corner_radius' not in data, 'Incompatible contact disc options')
    radius = number(data['smd_corner_radius']) if 'smd_corner_radius' in data else None
    mask_margin = number(data['smd_mask_margin']) if 'smd_mask_margin' in data else None
    require(radius is None or radius > 0, 'Corner radius must be positive')
    require(mask_margin is None or mask_margin >= 0, 'Mask margin must be nonnegative')
    # Some modules specify different reductions per axis. A KiCad pad margin
    # would reduce both axes equally. A fifth value optionally shifts the
    # stencil in local X for a particular land size, measured from its centre.
    apertures = {}
    paste_dx = {}
    used_sizes = set()
    if 'smd_paste_sizes' in data:
        sizes = data['smd_paste_sizes']
        require(isinstance(sizes, list) and sizes and radius is None,
                'Expected paste sizes for SMD lands')
        for size in sizes:
            require(isinstance(size, list) and len(size) in (4, 5),
                    'Expected copper and paste width and height, optionally followed by X offset')
            cw, ch, pw, ph = map(number, size[:4])
            require(0 < pw <= cw and 0 < ph <= ch and (cw, ch) not in apertures,
                    'Duplicate copper size or invalid paste aperture')
            apertures[cw, ch] = pw, ph
            if len(size) == 5:
                dx = number(size[4])
                require('paste_outset_x' not in data and abs(dx) <= (cw - pw) / 2 + 1e-9,
                        'X offset must keep paste inside copper and cannot combine with paste outset')
                paste_dx[cw, ch] = dx
    outset = number(data.get('paste_outset_x', 0))
    require('paste_outset_x' not in data or (outset > 0 and apertures), 'Expected positive paste shift and aperture sizes')
    # A single-row connector can reference the toe edge instead of the pad centre.
    shift_y = number(data.get('paste_offset_y', 0))
    if 'paste_offset_y' in data:
        require(shift_y != 0 and not outset and apertures and all(
            abs(shift_y) <= (h - ph) / 2 + 1e-9 for (_, h), (_, ph) in apertures.items()),
            'Expected a vertical paste shift contained within each pad')
    chamfer = 0
    if thermal is not None:
        if 'top_left_cut' in thermal:
            chamfer = number(thermal['top_left_cut'])
            require(chamfer > 0 and 'mask_opening' not in thermal and len(thermal['windows']) == 1,
                    'Chamfered EP needs one centred paste aperture')
        require(set(thermal) - {'mask_margin', 'mask_opening', 'top_left_cut'} == {'number', 'drawing_pin', 'net', 'windows', 'coverage_percent'}
                and thermal['net'].strip() and thermal['windows'], 'Incomplete thermal mapping')
        require(not {'mask_margin', 'mask_opening'} <= thermal.keys(), 'Choose one EP mask definition')
        if 'mask_margin' in thermal:
            require(number(thermal['mask_margin']) >= 0, 'EP mask margin must be nonnegative')
        ep = pin_id(thermal['number'])
        pin_id(thermal['drawing_pin'])
    # Extra rectangles form a single connected SMD pad, e.g. a shared power drain.
    # Coordinates use the same drawing frame as the base rectangle, before reflection.
    extensions = data.get('smd_extensions', {})
    require(isinstance(extensions, dict), 'Expected a mapping of pads to extensions')
    # A hand-soldered flex can have mask openings but no stencil apertures.
    # On a straddle connector, only the common shell terminals wrap the edge.
    mirror = pin_id(data['edge_mirror_pin']) if 'edge_mirror_pin' in data else None
    if mirror:
        require(view == 'top' and set(data) <= {'view', 'body', 'margin', 'pads', 'common',
                'smd_no_paste', 'edge_mirror_pin', 'evidence'}
                and all(len(row) == 5 for row in data['pads']),
                'Expected plain top-view rectangular edge lands')
    no_paste = data.get('smd_no_paste', [])
    require(isinstance(no_paste, list), 'Expected list of stencil exclusions')
    dry = {pin_id(k) for k in no_paste}
    require(len(dry) == len(no_paste) and disc not in dry and not (thermal and ep in dry)
            and not (dry and apertures), 'Conflicting stencil exclusions')
    triangles = data.get('smd_triangles', {})
    require(isinstance(triangles, dict), 'Expected triangle pad mapping')
    triangular = {pin_id(k): v for k, v in triangles.items()}
    require(len(triangular) == len(triangles), 'Repeated triangle pad')
    tabs = {pin_id(k): v for k, v in extensions.items()}
    require(len(tabs) == len(extensions), 'Repeated extension pad number')
    # Mask-defined power lands can coexist with ordinary signal leads (TI RNM).
    defined = data.get('smd_defined', {})
    require(isinstance(defined, dict), 'Expected a mapping of mask-defined pads')
    power = {pin_id(k): v for k, v in defined.items()}
    require(len(power) == len(defined), 'Repeated mask-defined pad')
    # Some modules specify multiple apertures per ordinary copper land.
    # Keep these distinct from mask-defined lands, which require an inset.
    explicit = data.get('smd_paste_windows', {})
    require(isinstance(explicit, dict), 'Expected a mapping of stencil windows')
    stencil_pins = {pin_id(k): {'windows': v} for k, v in explicit.items()}
    require(len(stencil_pins) == len(explicit) and not set(stencil_pins).intersection(power),
            'Repeated stencil pad')
    power.update(stencil_pins)
    require(not (dry & set(power)), 'Pad has its own paste settings')
    # Two touching paste rectangles per castellation. The join lies on the
    # module edge, with a narrower aperture beneath the carrier.
    stepped = 'castellated_stencil' in data
    if stepped:
        stencil = data['castellated_stencil']
        require(isinstance(stencil, list) and len(stencil) == 3 and
                not set(data) - {'view', 'body', 'margin', 'pads', 'pin_one', 'evidence',
                                 'castellated_stencil'} and body[0] == -body[2],
                'Expected a centred castellated module with [inner length, inner height, outer length]')
        inner, narrow, outer = map(number, stencil)
        require(min(inner, narrow, outer) > 0, 'Invalid castellated aperture')
    # ZTE section 6.1.4 references three different edges of each perimeter land.
    perimeter = 'perimeter_stencil' in data
    if perimeter:
        stencil = data['perimeter_stencil']
        require(isinstance(stencil, list) and len(stencil) == 3 and
                not set(data) - {'view', 'body', 'margin', 'pads', 'pin_one', 'evidence',
                                 'perimeter_stencil', 'front_copper_keepout'}
                and body[0] == -body[2] and body[1] == -body[3],
                'Expected centred module with [heel inset, side inset, toe extension]')
        heel, side_inset, extension = map(number, stencil)
        require(min(heel, side_inset, extension) > 0, 'Invalid perimeter stencil')
    # Inset square LGA lands and the short axis of perimeter lands. Extend
    # the long axis at the toe and inset the heel, toward the module edge.
    lga = 'lga_stencil' in data
    trim = data.get('lga_inner_trim', {})
    if 'lga_inner_trim' in data:
        require(lga and isinstance(trim, dict) and trim and all(type(n) is int and n > 0 for n in trim),
                'Expected LGA inward-edge paste trim by pad number')
        trim = {pin: number(amount) for pin, amount in trim.items()}
    if lga:
        stencil = data['lga_stencil']
        require(isinstance(stencil, list) and len(stencil) == 2 and
                not set(data) - {'view', 'body', 'margin', 'pads', 'pin_one', 'evidence',
                                 'lga_stencil', 'lga_inner_trim'} and body[0] == -body[2] and body[1] == -body[3],
                'Expected a centred LGA with [inset, toe extension]')
        inset, toe = map(number, stencil)
        require(0 < inset < toe, 'Invalid LGA paste allowance')
    cuts, cut_boxes = {}, {}
    if 'smd_chamfers' in data:
        raw = data['smd_chamfers']
        require(isinstance(raw, dict) and raw and view == 'top' and not set(data) - {
            'view', 'body', 'margin', 'pads', 'pin_one', 'evidence', 'smd_chamfers'},
            'Expected top-view chamfered lands with standard stencil')
        for pin, params in raw.items():
            key = pin_id(pin)
            require(key not in cuts and isinstance(params, list) and len(params) >= 2,
                    'Expected unique chamfer pad with depth and corners')
            depth, *corners = params
            require(all(c in ('top_left', 'top_right', 'bottom_left', 'bottom_right')
                        for c in corners) and len(set(corners)) == len(corners),
                    'Invalid or repeated chamfer corner')
            cuts[key] = (number(depth), corners)
    rotations = {}
    if 'smd_rotation_degrees' in data:
        raw = data['smd_rotation_degrees']
        require(isinstance(raw, dict) and raw and not set(data) - {
            'view', 'body', 'margin', 'pads', 'round_body', 'pin_one', 'evidence',
            'smd_rotation_degrees'}, 'Pad angles require simple SMD lands')
        for pin, angle in raw.items():
            key = pin_id(pin)
            require(key not in rotations and 0 < abs(number(angle)) <= 180,
                    'Expected a unique pad and a nonzero angle within ±180 degrees')
            rotations[key] = sign * angle
    for row in data['pads']:
        # SMD may append "oval" or "circle". Drilled pads append both finished hole dimensions.
        require(isinstance(row, list) and len(row) in (5, 6, 7), 'Invalid pad row')
        n, *values = row
        smd_shape = 'rect'
        if len(row) == 6:
            smd_shape = values.pop()
            require(smd_shape in ('oval', 'circle'), 'Expected oval, circle or two drill dimensions')
        oval = smd_shape == 'oval'
        x, y, w, h, *hole = map(number, values)
        x *= sign
        box = bounds(x, y, w, h)
        at_angle = ''
        if rotations:
            require(len(row) == 5, 'Pad rotation supports rectangular SMD lands only')
            angle = rotations.get(str(n))
            if angle is not None:
                # KiCad angles are counterclockwise. Enclose every corner for
                # conservative collision, polarity mark and courtyard checks.
                a = math.radians(angle)
                c, s = abs(math.cos(a)), abs(math.sin(a))
                box = bounds(x, y, w*c + h*s, w*s + h*c)
                at_angle = f' {angle}'
        if round_lga is not None:
            require(len(row) == 5 and w == h and round_lga <= w,
                    'Circular LGA aperture must fit a round SMD pad')
        if perimeter:
            vertical = h > w
            axis, cross, length, width, edge, limit = (
                (y, x, h, w, body[3], body[2]) if vertical else (x, y, w, h, body[2], body[3]))
            require(len(row) == 5 and length > width > 2*side_inset
                    and abs(cross) + width/2 <= limit and 0 < abs(axis) - length/2
                    and abs(axis) - length/2 + heel < edge < abs(axis) + length/2
                    and extension < length/2, 'Check perimeter land and aperture against module edge')
            centre = abs(axis) + (heel + extension)/2
            px, py = (x, math.copysign(centre, y)) if vertical else (math.copysign(centre, x), y)
            along, across = length + extension - heel, width - 2*side_inset
            pw, ph = (across, along) if vertical else (along, across)
            px, py, pw, ph = (round(v, 9) for v in (px, py, pw, ph))
            paste = bounds(px, py, pw, ph)
            box = (min(box[0], paste[0]), min(box[1], paste[1]),
                   max(box[2], paste[2]), max(box[3], paste[3]))
        if lga:
            require(len(row) == 5 and min(w, h) > 2*toe, 'Expected rectangular LGA lands')
            px, py = x, y
            pw, ph = w - 2*inset, h - 2*inset
            if n in trim:
                # LARA's four extra inner lands have less paste on the edge facing X=0.
                extra = trim.pop(n)
                require(w == h and abs(x) > w/2 and 0 < extra < pw/2,
                        'Invalid inner LGA paste trim')
                px += math.copysign(extra/2, x)
                pw -= extra
            elif w > h:
                require(abs(x) > w/2, 'LGA land must face a side')
                px += math.copysign((toe + inset)/2, x)
                pw += toe + inset
            elif w < h:
                require(abs(y) > h/2, 'LGA land must face an end')
                py += math.copysign((toe + inset)/2, y)
                ph += toe + inset
            px, py, pw, ph = (round(v, 9) for v in (px, py, pw, ph))
            paste = bounds(px, py, pw, ph)
            require(body[0] <= paste[0] and body[1] <= paste[1]
                    and body[2] >= paste[2] and body[3] >= paste[3], 'LGA paste outside module')
            box = (min(box[0], paste[0]), min(box[1], paste[1]),
                   max(box[2], paste[2]), max(box[3], paste[3]))
        if stepped:
            edge = body[2]
            require(len(row) == 5 and 0 < abs(x) - w/2 <= edge - inner and narrow < h
                    and edge < abs(x) + w/2 <= edge + outer <= edge + w
                    and body[1] <= y - h/2 < y + h/2 <= body[3],
                    'Check castellated pad and stencil against module edge')
        n = '' if n == '' else pin_id(n)
        land_cut = cuts.get(n)
        if land_cut:
            require(len(row) == 5 and 0 < land_cut[0] <= min(w, h)/2, 'Invalid SMD chamfer')
            cut_boxes[box] = land_cut
        require(all(separate(box, b) or clear_of_cut(box, land_cut, b) or
                    clear_of_cut(b, cut_boxes.get(b), box) for b in boxes),
                'Touching or overlapping pad bounds')
        boxes.append(box)
        if n:
            used[n] += 1
            contacts.append((n, x, y))
        if hole:
            require(n not in dry, 'Only SMD terminals can exclude paste')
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
            if smd_shape == 'circle':
                # Round inner lands alongside rectangular perimeter terminals.
                require(w == h and not set(data) - {'view', 'body', 'margin', 'pads', 'pin_one', 'evidence',
                                                    'acoustic_port', 'smd_paste_sizes'},
                        'Circular SMD requires equal axes and simple lands')
            kind, shape, drill = 'smd', smd_shape, ''
            layers = '"F.Cu" "F.Mask"'
            if round_lga is not None:
                shape = 'circle'
                root.append(sx.parse(f'(pad "" smd circle (at {x} {y}) '
                                     f'(size {round_lga} {round_lga}) (layers "F.Paste"))'))
            elif n == disc:
                require(w == h and not oval, 'Contact disc requires a circular land')
                shape = 'circle'
            elif lga or perimeter:
                root.append(sx.parse(f'(pad "" smd rect (at {px} {py}) (size {pw} {ph}) (layers "F.Paste"))'))
            elif stepped:
                for centre, pw, ph in ((edge - inner/2, inner, narrow), (edge + outer/2, outer, h)):
                    px = round(math.copysign(centre, x), 9)
                    root.append(sx.parse(f'(pad "" smd rect (at {px} {y}) (size {pw} {ph}) (layers "F.Paste"))'))
            elif apertures and not (thermal and n == ep):
                require(not oval and (w, h) in apertures, 'Missing SMD paste size')
                used_sizes.add((w, h))
                pw, ph = apertures[w, h]
                if smd_shape == 'circle':
                    require(pw == ph and (w, h) not in paste_dx, 'Expected concentric circular paste')
                require(not outset or (abs(x) > w/2 and outset < pw/2 and pw == w),
                        'Paste shift requires lateral full-width apertures')
                px = round(x + math.copysign(outset, x), 9) if outset else x
                if (w, h) in paste_dx:
                    px = round(x + sign * paste_dx[w, h], 9)
                py = round(y + shift_y, 9) if shift_y else y
                root.append(sx.parse(f'(pad "" smd {smd_shape} (at {px} {py}) (size {pw} {ph}) (layers "F.Paste"))'))
            elif not thermal or n != ep:
                if n not in dry:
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
                exposed_area = mw*mh
                if chamfer:
                    require(chamfer <= min(w, h)/2, 'EP chamfer too large')
                    corner_name = 'top_left' if sign == 1 else 'top_right'
                    exposed_area -= chamfer**2 / 2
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
                    if chamfer:
                        require(not corner and (u, v) == (x, y), 'Expected a centred chamfered aperture')
                        # Match the normal clearance on the diagonal to the straight edges.
                        delta = (w-a)/2
                        cut = chamfer - (2-math.sqrt(2))*delta
                        require(abs(h-b-2*delta) < 1e-6 and 0 < cut <= min(a, b)/2, 'Check EP stencil inset')
                        area -= cut**2 / 2
                        shape_paste = 'roundrect'
                        ratio = f' (roundrect_rratio 0) (chamfer_ratio {cut/min(a,b):.9g}) (chamfer {corner_name})'
                    root.append(sx.parse(f'(pad "" smd {shape_paste} (at {u} {v}) (size {a} {b}) '
                                         f'(layers "F.Paste"){ratio})'))
                require(abs(100*area/exposed_area - number(thermal['coverage_percent'])) <= .1, 'Check EP paste coverage')
        require(not (thermal and n == ep and hole), 'EP must be an SMD pad')
        extra = ''
        if not hole and radius is not None and not (thermal and n == ep):
            require(not oval and radius <= min(w, h)/2,
                    'Corner radius requires a compatible rectangular SMD pad')
            shape = 'roundrect'
            extra += f' (roundrect_rratio {radius/min(w, h):.9g})'
        if n in cuts:
            depth, corners = cuts[n]
            shape = 'roundrect'
            extra = (f' (roundrect_rratio 0) (chamfer_ratio {depth/min(w,h):.9g})'
                     f' (chamfer {" ".join(corners)})')
        if chamfer and n == ep:
            shape = 'roundrect'
            extra = f' (roundrect_rratio 0) (chamfer_ratio {chamfer/min(w,h):.9g}) (chamfer {corner_name})'
        if n in power:
            settings = power[n]
            require(shape == 'rect' and not hole and 'F.Paste' in layers and isinstance(settings, dict)
                    and (n in stencil_pins or set(settings) in ({'inset'}, {'inset', 'windows'})),
                    'Invalid mask-defined pad')
            inset = 0 if n in stencil_pins else number(settings['inset'])
            require(n in stencil_pins or 0 < 2*inset < min(w, h), 'Invalid mask inset')
            if 'windows' in settings:
                require(n not in tabs and isinstance(settings['windows'], list) and settings['windows'],
                        'Expected paste windows on a rectangular land')
                layers = '"F.Cu" "F.Mask"'
                prior = []
                for window in settings['windows']:
                    require(isinstance(window, list) and len(window) == 4, 'Expected rectangular paste window')
                    u, v, a, b = map(number, window)
                    u *= sign
                    rect = bounds(u, v, a, b)
                    require(abs(u-x)+a/2 <= w/2-inset+1e-7 and abs(v-y)+b/2 <= h/2-inset+1e-7
                            and all(separate(rect, other) for other in prior), 'Invalid power pad paste window')
                    prior.append(rect)
                    root.append(sx.parse(f'(pad "" smd rect (at {u} {v}) (size {a} {b}) (layers "F.Paste"))'))
            else:
                extra += f' (solder_paste_margin {-inset:g})'
        if n in triangular:
            # Absolute right-angle vertex and signed lengths of its X and Y legs.
            tri = triangular[n]
            require(shape == 'rect' and not hole and n not in power and 'F.Paste' in layers
                    and isinstance(tri, list) and len(tri) == 4, 'Invalid triangle pad')
            tx, ty, dx, dy = map(number, tri)
            tx, dx = sign*tx, sign*dx
            require(abs(dx) > 1e-6 and abs(dy) > 1e-6, 'Degenerate triangle pad')
            for u in box[::2]:
                for v in box[1::2]:
                    a, b = (u-tx)/dx, (v-ty)/dy
                    require(a >= 0 and b >= 0 and a+b <= 1, 'Anchor outside triangle')
            envelope = bounds(tx+dx/2, ty+dy/2, abs(dx), abs(dy))
            require(all(separate(envelope, b) for b in boxes if b is not box),
                    'Triangle touches another land')
            boxes.append(envelope)
            shape = 'custom'
            points = ' '.join(f'(xy {u-x:.9g} {v-y:.9g})'
                              for u, v in [(tx, ty), (tx+dx, ty), (tx, ty+dy)])
            extra += (' (options (clearance outline) (anchor rect))'
                      f' (primitives (gr_poly (pts {points}) (width 0) (fill yes)))')
        if n in tabs:
            require(shape == 'rect' and not hole and 'F.Paste' in layers
                    and isinstance(tabs[n], list) and tabs[n], 'Expected a plain SMD anchor with extensions')
            shape = 'custom'
            primitives = []
            for tab in tabs[n]:
                require(isinstance(tab, list) and len(tab) == 4, 'Invalid extension rectangle')
                tx, ty, tw, th = map(number, tab)
                if n in power:
                    require(min(tw, th) > 2*inset, 'Mask inset hides extension')
                rect = bounds(sign*tx, ty, tw, th)
                require(all(min(box[i+2], rect[i+2]) > max(box[i], rect[i]) + 1e-6 for i in (0, 1)),
                        'Extension must overlap the anchor')
                require(all(separate(rect, b) for b in boxes if b is not box), 'Extension touches another land')
                boxes.append(rect)
                primitives.append(f'(gr_rect (start {rect[0]-x:.9g} {rect[1]-y:.9g}) '
                                  f'(end {rect[2]-x:.9g} {rect[3]-y:.9g}) (width 0) (fill yes))')
            extra += ' (options (clearance outline) (anchor rect)) (primitives ' + ' '.join(primitives) + ')'
        mask = thermal.get('mask_margin', mask_margin) if thermal and n == ep else mask_margin
        if n in power and n not in stencil_pins:
            mask = -inset
        if not hole and mask is not None and 'F.Mask' in layers:
            extra += f' (solder_mask_margin {mask:g})'
        root.append(sx.parse(f'(pad "{n}" {kind} {shape} (at {x} {y}{at_angle}) (size {w} {h}) {drill} (layers {layers}){extra})'))
        if n == mirror:
            root.append(sx.parse(f'(pad "{n}" smd rect (at {x} {y}) (size {w} {h}) (layers "B.Cu" "B.Mask"))'))
            used[n] += 1
    if 'acoustic_port' in data:
        acoustic_port(data, root, boxes, contacts, used, body)
    require(all(used[n] == 1 for n in rotations), 'Expected one land per rotated terminal')
    if mirror:
        require(used[mirror] >= 2 and len(used) > 1 and set(used) == dry,
                'Expected common edge contacts and stencil-free terminals')
    if disc is not None:
        require(used[disc] == 1 and any(pin_id(p[0]) == disc for p in data['pads'] if len(p) == 5),
                'Expected one undrilled contact disc')
    require(all(used[n] == 1 for n in dry if n != mirror), 'Expected one SMD terminal per stencil exclusion')
    require(all(used[n] == 1 for n in cuts), 'Chamfer needs one unique pad')
    require(all(used[n] == 1 for n in triangular), 'Triangle needs one unique anchor')
    require(all(used[n] == 1 for n in tabs), 'Extensions need one uniquely numbered anchor')
    require(all(used[n] == 1 for n in power), 'Mask-defined pads must be unique')
    require(not trim, 'Unknown inner LGA paste pad')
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
    keepouts = set(data) & {'front_copper_keepout', 'outer_copper_keepout'}
    require(len(keepouts) <= 1, 'Choose one copper keepout type')
    if keepouts:
        kind, = keepouts
        area = data[kind]
        zone_layers = '(layers "F.Cu" "B.Cu")' if kind == 'outer_copper_keepout' else '(layer "F.Cu")'
        require(isinstance(area, list) and len(area) == 4, 'Expected keepout [x, y, width, height]')
        x, y, w, h = map(number, area)
        rect = bounds(sign*x, y, w, h)
        x1, y1, x2, y2 = rect
        require(body[0] <= x1 and body[1] <= y1 and x2 <= body[2] and y2 <= body[3],
                'Keepout outside package')
        require(all(separate(rect, b) for b in boxes), 'Keepout touches a contact')
        root.append(sx.parse(
            f'(zone (net 0) (net_name "") {zone_layers} (hatch edge 0.5) '
            '(connect_pads (clearance 0)) (min_thickness 0.1) '
            '(keepout (tracks not_allowed) (vias not_allowed) (pads not_allowed) '
            '(copperpour not_allowed) (footprints allowed)) '
            f'(polygon (pts (xy {x1} {y1}) (xy {x2} {y1}) (xy {x2} {y2}) (xy {x1} {y2}))))'))
    if 'pin_one' in data:
        dot, extent = pin_one_dot(data['pin_one'], sign, body, contacts, boxes)
        root.append(dot)
        boxes.append(extent)
    root.append(['attr', 'through_hole' if plated else 'smd'])
    all_boxes = [body] + boxes
    courtyard = [round(fn(b[i] for b in all_boxes) + delta, 6)
                 for i, (fn, delta) in enumerate([(min, -margin)]*2 + [(max, margin)]*2)]
    outline = [('F.CrtYd', .05, courtyard)]
    if 'round_body' in data:
        require(data['round_body'] is True and body[0] == body[1] == -body[2] == -body[3],
                'Round body requires a centred diameter in both axes')
        # Keep the conservative rectangular courtyard including the polarity mark.
        root.append(sx.parse(f'(fp_circle (center 0 0) (end {body[2]} 0) '
                             '(stroke (width 0.1) (type solid)) (fill no) (layer "F.Fab"))'))
    else:
        outline.insert(0, ('F.Fab', .1, body))
    if mirror:
        outline.append(('B.CrtYd', .05, courtyard))
    for layer, line, (x1, y1, x2, y2) in outline:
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


def check_thermal_pin(pin, net):
    """An isolated solder land (e.g. MCP2221A ML pad 17) must stay no-connect."""
    allowed = ('no_connect',) if net == 'NC' else ('power_in', 'passive')
    require(sx.value(pin, 'name') == net and pin[1] in allowed,
            'Check exposed pad net and electrical type')


def registered_selection(key, selections):
    """Check the reviewed source IDs without requiring a KiCad installation."""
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
    require(row and set(custom) == {LIB + ':' + key} and selections.get('allow_project_fallback') is False,
            f'{key}: Unregistered custom CAD selection')
    for kind in KINDS:
        require(row.get(kind) == selections.get(kind),
                f'{key}: Unregistered custom CAD selection for {kind}, '
                f'expected {row.get(kind)!r}, got {selections.get(kind)!r}')
    return row


def check(key, selections, masters):
    """Validate the reviewed recipe and electrical numbers before emitting assets."""
    row = registered_selection(key, selections)
    if not row:
        return
    custom = {LIB + ':' + key}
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
    port = spec.get('footprint', {}).get('acoustic_port')
    if port:
        check_thermal_pin(pins[pin_id(port['ground'])], 'GND')
    thermal = spec.get('footprint', {}).get('thermal')
    if thermal:
        pin = pins[pin_id(thermal['number'])]
        check_thermal_pin(pin, thermal['net'])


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

