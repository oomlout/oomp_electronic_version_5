"""Read-only CAD measurements in mm. Nominal geometry never establishes physical approval."""
import argparse
from collections import Counter
import csv
import hashlib
from html import escape
from itertools import combinations
import json
import math
from pathlib import Path

from kicad_agents import cad_custom as custom, kicad_sexpr as sx

require = custom.require


def dimensions(values, zero=False):
    for value in values:
        require(math.isfinite(value) and (value >= 0 if zero else value > 0), 'Invalid dimension or tolerance')


def bore(hole, lead, offset):
    """Minimum radial edge clearance to a finished capsule, including rounded slot ends."""
    require(len(lead) in (1, 2), 'Lead needs a diameter or width and height')
    dimensions([*hole, *lead])
    dimensions([offset], True)
    w, h = hole
    # Distance to the centreline segment of the capsule. A convex distance
    # reaches its maximum on a corner of an axis-aligned rectangular blade.
    if len(lead) == 1:
        reach = lead[0]/2
    else:
        reach = math.hypot(max(0, lead[0] - max(0, w-h)), max(0, lead[1] - max(0, h-w)))/2
    margin = min(w, h)/2 - reach - offset
    return dict(radial_margin_mm=round(margin, 9), positive_clearance=margin > 1e-9,
                minimum_finished_xy=hole, maximum_lead=lead, worst_radial_offset=offset)


def overlap(land, lead, offset):
    """Minimum intersection of two axis-aligned rectangles at independent offset extremes."""
    dimensions([*land, *lead])
    dimensions(offset, True)
    widths = [max(0, min(a, b, (a+b)/2 - d)) for a, b, d in zip(land, lead, offset, strict=True)]
    return dict(minimum_overlap_xy=[round(v, 9) for v in widths],
                minimum_area_mm2=round(math.prod(widths), 9))


def pad_info(pad):
    at = sx.child(pad, 'at')
    angle = float(at[3]) if len(at) > 3 else 0
    require(angle % 90 == 0, 'Non-orthogonal pad requires manual measurement')
    x, y = map(float, at[1:3])
    size = list(map(float, sx.child(pad, 'size')[1:3]))
    dimensions(size)
    require(all(map(math.isfinite, (x, y))), 'Invalid pad location')
    hole = sx.child(pad, 'drill')
    drill = []
    if hole:
        require(not sx.child(hole, 'offset'), 'Offset drill requires manual measurement')
        drill = list(map(float, hole[2:4])) if hole[1] == 'oval' else [float(hole[1])]*2
        dimensions(drill)
    if angle % 180:
        size.reverse()
        drill.reverse()
    shape = pad[3]
    require(shape in ('rect', 'roundrect', 'circle', 'oval') and not sx.child(pad, 'chamfer'),
            'Unsupported shape or chamfer. Inspect in KiCad.')
    ratio = float(sx.value(pad, 'roundrect_rratio', 0)) if shape == 'roundrect' else (
        0.5 if shape in ('oval', 'circle') else 0)
    require(0 <= ratio <= .5, 'Invalid pad corner radius')
    return dict(number=str(pad[1]), kind=pad[2], shape=shape, xy=[x, y], size=size,
                drill=drill, radius=min(size)*ratio, layers=sx.child(pad, 'layers')[1:],
                overrides={k: float(sx.value(pad, k)) for k in
                           ('solder_mask_margin', 'solder_paste_margin', 'solder_paste_margin_ratio')
                           if sx.child(pad, k)})


def box(pad):
    return custom.bounds(*pad['xy'], *pad['size'])


def separation(a, b):
    """Signed gap between axis-aligned bounding boxes along the closest separating axis."""
    return max(a[0]-b[2], b[0]-a[2], a[1]-b[3], b[1]-a[3])


def stencil(pads, ep, overrides):
    """Measure only an unambiguous rectangular EP with explicit, contained paste geometry."""
    copper = [p for p in pads if p['number'] == ep and p['kind'] == 'smd' and 'F.Cu' in p['layers']]
    exposed = [p for p in copper if 'F.Mask' in p['layers']]
    separate_mask = not exposed and len(copper) == 1 and copper[0]['shape'] == 'rect'
    if separate_mask:
        base = copper[0]
        masks = [p for p in pads if 'F.Mask' in p['layers'] and separation(box(p), box(base)) < 0]
        require(len(masks) == 1 and masks[0]['layers'] == ['F.Mask'] and not masks[0]['number']
                and masks[0]['kind'] == 'smd' and masks[0]['xy'] == base['xy']
                and all(a < b for a, b in zip(masks[0]['size'], base['size']))
                and not masks[0]['overrides'].get('solder_mask_margin')
                and not overrides.get('solder_mask_margin'), 'Ambiguous independent EP mask')
        exposed = masks
    require(len(exposed) == 1 and exposed[0]['shape'] == 'rect',
            'Need exactly one rectangular front EP with a mask layer. Review split or irregular geometry manually.')
    land = exposed[0]
    border = box(land)
    copper_border = box(copper[0]) if separate_mask else border
    apertures = []
    drills = []
    for pad in pads:
        rect = box(pad)
        if pad['drill'] and (pad['number'] == ep or separation(rect, border) < 0):
            drills.append(pad)
        if 'F.Paste' not in pad['layers'] or separation(rect, copper_border) >= 0:
            continue
        require(pad['number'] in ('', ep) and all(border[i] <= rect[i]+1e-9 and rect[i+2] <= border[i+2]+1e-9
                                                 for i in (0, 1)), 'Paste crosses EP boundary')
        require(not any((pad['overrides'].get(k, 0) or overrides.get(k, 0)) for k in
                        ('solder_paste_margin', 'solder_paste_margin_ratio')),
                'Check paste expansion overrides against actual plotted stencil')
        apertures.append(pad)
    require(apertures, 'No EP paste apertures found')
    webs = [separation(box(a), box(b)) for a, b in combinations(apertures, 2)]
    require(all(w > 1e-9 for w in webs), 'Overlapping or touching aperture bounds')
    area = sum(math.prod(p['size']) - (4-math.pi)*p['radius']**2 for p in apertures)
    risk = [p['xy'] for p in drills if any(separation(custom.bounds(*p['xy'], *p['drill']), box(a)) <= 0
                                           for a in apertures)]
    return dict(number=ep, front_copper_rectangles=[p['size'] for p in copper],
                reference_land=land['size'], aperture_count=len(apertures),
                paste_mm2=round(area, 6), nominal_percent_of_reference_land=round(area*100/math.prod(land['size']), 4),
                min_axis_web_lower_bound_mm=round(min(webs), 6) if webs else None,
                drills_to_review=len(drills), possible_drill_under_paste_xy=risk,
                check='Confirm EP net, mask, plotted stencil openings, thickness, vias, fill and thermal design.')


def measure(root, ep=None):
    require(root[0] == 'footprint' and sx.value(root, 'layer') == 'F.Cu', 'Expected a front KiCad footprint')
    pads = [pad_info(p) for p in sx.children(root, 'pad')]
    require(pads, 'No pads')
    overrides = {k: float(sx.value(root, k)) for k in
                 ('solder_mask_margin', 'solder_paste_margin', 'solder_paste_margin_ratio') if sx.child(root, k)}
    result = dict(name=root[1], physical_number_counts=Counter(p['number'] for p in pads if p['number']),
                  unnumbered=sum(not p['number'] for p in pads), footprint_overrides=overrides,
                  centres={axis: sorted({p['xy'][i] for p in pads if p['number']})
                           for i, axis in enumerate('xy')}, pads=pads)
    if ep:
        require(not any(sx.value(item, 'layer') == 'F.Mask' for item in root if isinstance(item, list)),
                'Additional mask graphics require plotted mask inspection')
        require(not any(sx.value(item, 'layer') == 'F.Paste' for item in root if isinstance(item, list)),
                'Additional paste graphics require plotted stencil inspection')
        result['stencil'] = stencil(pads, ep, overrides)
    return result


def diagram(data):
    """Numbered component-side pad map. Separate from KiCad's authoritative plot."""
    pads = data['pads']
    boxes = [box(p) for p in pads]
    x, y = min(b[0] for b in boxes), min(b[1] for b in boxes)
    w, h = max(b[2] for b in boxes)-x, max(b[3] for b in boxes)-y
    scale = min(1460/w, 950/h)
    height = h*scale+210
    title = data['name']
    if len(title) > 75:
        title = '…' + title[-74:]
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="{height:.1f}" '
           f'viewBox="0 0 1600 {height:.1f}" font-family="Arial,sans-serif">',
           '<rect width="100%" height="100%" fill="#f3f6f8"/>',
           f'<text x="52" y="52" font-size="31" fill="#132d41" font-weight="bold">{escape(title)}</text>',
           '<text x="52" y="88" font-size="23" fill="#355267">Component side   ·   +X right   ·   +Y down   ·   '
           'Red 1   /   Blue contacts   /   Gold mechanical   /   Green paste only   /   White drills</text>']
    labels = []
    for p in sorted(pads, key=lambda p: (bool(p['drill']), not p['number'])):
        px, py = p['xy']
        cx, cy = 800+(px-x-w/2)*scale, 135+(py-y)*scale
        n = p['number']
        colour = ('#bf4336' if n == '1' else '#245778' if n else
                  '#299875' if p['layers'] == ['F.Paste'] else '#b88223')
        for size, fill, radius in [(p['size'], colour, p['radius']), (p['drill'], 'white', 0)]:
            if not size:
                continue
            a, b = [t*scale for t in size]
            r = min(a, b)/2 if fill == 'white' else radius*scale
            svg.append(f'<rect x="{cx-a/2}" y="{cy-b/2}" width="{a}" height="{b}" rx="{r}" '
                       f'fill="{fill}" stroke="#132d41" stroke-width="0.8"/>')
        if n:
            a, b = [t*scale for t in (p['drill'] or p['size'])]
            fs = min(38, b*.76, a*1.32/len(n))
            ink = '#132d41' if p['drill'] else 'white'
            labels.append(f'<text x="{cx}" y="{cy+fs*.34}" font-size="{fs}" font-weight="bold" '
                          f'text-anchor="middle" fill="{ink}">{escape(n)}</text>')
    return '\n'.join(svg + labels + [
        f'<text x="52" y="{height-23}" font-size="20" fill="#355267">Nominal pad map only   ·   '
        'Check body, key, pin 1, mask and board edge on the KiCad plot and source drawing.</text></svg>'])


def compare_contacts(symbol, counts, path):
    """Check the independent, drawing-derived KiCad pin map and numbered pad multiplicity."""
    actual = {}
    require(symbol and symbol[0] == 'symbol' and not sx.child(symbol, 'extends'),
            'Use a resolved single symbol')
    for unit in sx.children(symbol, 'symbol'):
        for pin in sx.children(unit, 'pin'):
            key = sx.value(pin, 'number')
            require(key and key not in actual, f'Missing or repeated symbol pin {key}. Review alternate units.')
            actual[key] = [sx.value(pin, 'name'), str(pin[1]), counts.get(key, 0)]
    require(actual, 'No symbol pins')
    expected = {}
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        require(reader.fieldnames == ['number', 'name', 'type', 'pads'], 'Use number,name,type,pads')
        for row in reader:
            key = row['number']
            require(None not in row and all(row.values()) and key not in expected and
                    row['pads'].isdigit() and int(row['pads']) > 0, 'Invalid or repeated contact row')
            expected[key] = [row['name'], row['type'], int(row['pads'])]
    require(expected, 'Empty contact reference')
    return [dict(number=k, expected=expected.get(k), actual=actual.get(k), pads=counts.get(k, 0))
            for k in sorted(set(expected) | set(actual) | set(counts))
            if k not in expected or expected[k] != actual.get(k)]


def inspect(args):
    if args.draft:
        spec = custom.recipe(args.id, args.draft)
        root = custom.footprint(spec)
    else:
        if args.master:
            from kicad_agents.kicad_library_agent import Masters
            path = Masters().footprint_path(args.master)
            require(path is not None, 'Missing footprint master')
        else:
            path = args.file
        root = sx.parse(path.read_text(encoding='utf8'))
    data = measure(root, args.ep)
    if args.contacts:
        if args.symbol_file:
            symbols = sx.children(sx.parse(args.symbol_file.read_text(encoding='utf8')), 'symbol')
            require(len(symbols) == 1, 'Supply a single-symbol library')
            symbol = symbols[0]
        elif args.symbol:
            from kicad_agents.kicad_library_agent import Masters
            symbol = Masters().symbol(args.symbol)
        else:
            require(args.draft and 'symbol' in spec, 'Supply a symbol or a combined draft')
            symbol = custom.symbol(spec)
        data['contact_differences'] = compare_contacts(symbol, data['physical_number_counts'], args.contacts)
    if args.draft:
        data['drawing_view'] = spec['footprint']['view']
        data['multiplier_xy'] = [-1 if data['drawing_view'] == 'bottom' else 1, 1]
    if args.span:
        pair = []
        for n in args.span:
            matches = [p for p in data['pads'] if p['number'] == n]
            require(len(matches) == 1, 'Choose two uniquely numbered pads')
            pair.append(matches[0]['xy'])
        data['delta_xy'] = [round(b-a, 9) for a, b in zip(*pair)]
    if args.map:
        content = diagram(data)
        path = custom.research_directory(args.worker)/'maps'/(hashlib.sha256(content.encode()).hexdigest()[:16]+'.svg')
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf8')
        data['map'] = str(path)
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest='command', required=True)
    fit = modes.add_parser('bore')
    fit.add_argument('--hole', type=float, nargs=2, required=True)
    fit.add_argument('--lead', type=float, nargs='+', required=True)
    fit.add_argument('--offset', type=float, required=True)
    smd = modes.add_parser('overlap')
    for key in ('land', 'lead', 'offset'):
        smd.add_argument('--'+key, nargs=2, type=float, required=True)
    fp = modes.add_parser('pads')
    inputs = fp.add_mutually_exclusive_group(required=True)
    inputs.add_argument('--master')
    inputs.add_argument('--file', type=Path)
    inputs.add_argument('--draft', type=Path)
    fp.add_argument('--id')
    fp.add_argument('--ep')
    fp.add_argument('--span', nargs=2)
    fp.add_argument('--map', action='store_true')
    fp.add_argument('--worker', type=int, choices=range(1, 21), help='Isolate a swarm map')
    fp.add_argument('--contacts', type=Path, help='Independent number,name,type,pads CSV')
    symbols = fp.add_mutually_exclusive_group()
    symbols.add_argument('--symbol')
    symbols.add_argument('--symbol-file', type=Path)
    args = parser.parse_args()
    try:
        if args.command == 'bore':
            result = bore(args.hole, args.lead, args.offset)
        elif args.command == 'overlap':
            result = overlap(args.land, args.lead, args.offset)
        else:
            require(bool(args.id) == bool(args.draft), 'Use --id with --draft only')
            require(args.worker is None or args.map, 'Use --worker with --map')
            require(args.contacts or not (args.symbol or args.symbol_file), 'Supply --contacts')
            result = inspect(args)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
        if result.get('contact_differences'):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, IndexError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
