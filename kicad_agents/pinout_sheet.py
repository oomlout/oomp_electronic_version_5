"""Derive the printed sheet and physical layout from a reviewed package and KiCad."""
import re
from pathlib import Path

from kicad_agents import kicad_sexpr as sx


class UnsupportedLayout(ValueError):
    """A layout that would need a different pin projection or model alignment."""


def sources(part):
    cad = part / 'data/kicad'
    return cad / (part.name + '.kicad_sym'), cad / 'machine_solder' / (part.name + '.kicad_mod')


def reference(span):
    if span < 15:
        return 'Rice grain', 5
    return 'AA battery', 50.5


def identifiers(part):
    """Read the assigned short code, including any catalogue disambiguator."""
    import yaml
    path = part/'working.yaml'
    if not path.is_file():
        # A staged KiCad bundle may omit the rest of the catalogue entry.
        path = Path(__file__).resolve().parents[1]/'parts'/part.name/'working.yaml'
    try:
        data = yaml.load(path.read_bytes(), Loader=getattr(yaml, 'CBaseLoader', yaml.BaseLoader))
        code = data['md5_6_alpha']
        words = data['bip_39_4_word_space']
        if not re.fullmatch('[a-z0-9]{1,6}', code) or len(words.split()) != 4:
            raise ValueError
        if len(code) < 6:
            # Older IC records hold only the base36 prefix. Follow OOMP's
            # oomp_labels.alpha_codes on workers without the sibling checkout.
            digest = data['md5']
            if not re.fullmatch('[0-9a-fA-F]{32}', digest) or int(code, 36) != int(digest[:6], 16):
                raise ValueError
            tail = int(digest[6:], 16)
            while len(code) < 6:
                letters = 'abcdefghijklmnopqrstuvwxyz'
                if re.fullmatch('[0-9a-f]{5}', code):
                    letters = letters[6:]
                tail, index = divmod(tail, len(letters))
                code += letters[index]
        return dict(md5_6_alpha=code, bip_39_4_word_space=words)
    except (OSError, KeyError, TypeError, AttributeError, ValueError, yaml.YAMLError) as exc:
        raise UnsupportedLayout('Missing or incomplete catalogue identifiers') from exc


def pin_rows(symbol, footprint, recipe):
    """Keep KiCad's top-view convention (+Y down) until Blender placement."""
    model = sx.children(footprint, 'model')
    if len(model) != 1 or not model[0][1].endswith('/' + recipe['model']['relative_path']):
        raise UnsupportedLayout('Footprint model differs from the display model')
    for key, default in [('scale', 1), ('rotate', 0), ('offset', 0)]:
        item = sx.child(model[0], key)
        if item and any(float(v) != default for v in sx.child(item, 'xyz')[1:]):
            raise UnsupportedLayout('Footprint has a transformed model')
    names = {}
    for unit in sx.children(sx.child(symbol, 'symbol'), 'symbol'):
        for pin in sx.children(unit, 'pin'):
            number = sx.value(pin, 'number')
            name = re.sub(r'~\{([^}]+)\}', r'/\1', sx.value(pin, 'name'))
            if names.setdefault(number, name) != name:
                raise UnsupportedLayout('Conflicting symbol names')
    pads = [(str(p[1]), *map(float, sx.child(p, 'at')[1:3]))
            for p in sx.children(footprint, 'pad') if p[1]]
    if len({p[1:] for p in pads}) != len(pads) or len(pads) < 2 or len(names) != len(pads) or set(names) != {p[0] for p in pads}:
        raise UnsupportedLayout('Need one numbered pad per symbol pin')
    xs, ys = zip(*(p[1:] for p in pads))
    cx, cy = (max(xs)+min(xs))/2, (max(ys)+min(ys))/2
    dx, dy = max(xs)-cx, max(ys)-cy
    pins = []
    header = recipe.get('package', '').startswith('right_angle_short_tail_2_54_')
    for number, x, y in pads:
        x, y = x-cx, y-cy
        if header and not dx and dy:
            # Rest on the housing's back, then turn the long contacts towards the viewer.
            side, x, y = 'B', y, -x
        elif dy == 0 and dx and len(pads) == 2:
            side = 'L' if x < 0 else 'R'
        elif dx and dy and abs(x) == dx and abs(y) < dy:
            side = 'L' if x < 0 else 'R'
        elif dx and dy and abs(y) == dy and abs(x) < dx:
            side = 'T' if y < 0 else 'B'
        else:
            # Dual-row ICs also have pads at all four footprint corners.
            if len(set(xs)) == 2 and len(set(ys)) > 2:
                side = 'L' if x < 0 else 'R'
            else:
                raise UnsupportedLayout('Need two horizontal terminals or perimeter leads')
        name = names[number]
        if recipe['family'] == 'led':
            name = {'K': 'Cathode', 'A': 'Anode'}.get(name, name)
        if name in ('', '~'):
            name = 'Terminal' if len(pads) == 2 else 'Pin'
        pins.append(dict(number=number, name=name, side=side, x=x, y=y))
    return pins


def layout(part, manifest):
    recipe = manifest['recipe']
    family, pkg = recipe['family'], recipe['package']
    radial = family == 'led' and pkg.startswith('radial_')
    bottom = family == 'led' and pkg.startswith('generic_smd_')
    header = (family == 'connector' and pkg.startswith('right_angle_short_tail_2_54_')
              and manifest['model']['actual_bounds_mm'][1] >= 15)
    if not (header or radial or bottom or family in ('chip_resistor', 'chip_capacitor')
            or re.match(r'(?:[tl]?qfp|soic|[mt]?ssop|sop)_', pkg.lower())):
        raise UnsupportedLayout('No reviewed projection for ' + pkg)
    sym, mod = sources(part)
    if not sym.is_file() or not mod.is_file():
        raise UnsupportedLayout('No generated symbol and machine footprint')
    pins = pin_rows(sx.parse(sym.read_text(encoding='utf8')), sx.parse(mod.read_text(encoding='utf8')), recipe)
    if (radial or bottom) and len(pins) != 2:
        raise UnsupportedLayout('LED needs two terminals')
    four = any(p['side'] in 'TB' for p in pins)
    width, depth, height = manifest['model']['actual_bounds_mm']
    length = height if radial else depth
    title = recipe.get('represented_mpn') or part.name.removeprefix('electronic_').replace('_', ' ')
    code = pkg.split('_')[0].upper()
    if header:
        if any(p['side'] != 'B' or p['name'] != 'Pin_' + p['number'] for p in pins):
            raise UnsupportedLayout('Expected a single row of generic header pins')
        width, length = length, width
        title = f'{len(pins)}-pin right-angle header'
        code = '2.54 mm pitch'
    elif family == 'led':
        title = title.replace('generic ', '').replace(' tinted', '').replace(' tint', '')
        code = 'Side view' if radial else 'Contacts up'
    elif family == 'chip_resistor':
        value = re.search(r'_(\d+(?:_\d+)?)_ohm(?:_|$)', part.name.removeprefix('electronic_resistor_' + code))
        if value:
            ohms = float(value[1].replace('_', '.'))
            divisor, prefix = (1e6, 'M') if ohms >= 1e6 else (1e3, 'k') if ohms >= 1e3 else (1, '')
            title = f'{ohms/divisor:g} {prefix}Ω resistor'
            code += '  ' + recipe.get('represented_mpn', '')
    elif len(pins) > 2:
        code += '-' + str(len(pins))
    span = max(width, length)
    label, size = reference(span)
    orientation = 'header' if header else 'side' if radial else 'bottom' if bottom else 'top'
    # Reserve the title block, dimension and label clearances in print pixels.
    # The reference lies across the bottom edge of the sheet at actual size.
    tiny = span < 3.5 and len(pins) == 2
    if header:
        w = max(width*1.42, size*1.43, length*3)
    elif tiny:
        w = max(size*1.42, width*3.85, length*4.5)
    else:
        w = max(width*(2.55 if four else 2.8), length*(2.65 if radial else 2.55),
                size*(1.43 if label == 'AA battery' else 2.7))
    scale = 4000/w
    tilt = .44 if four and not header else .63
    top = 1770 if four and not header else 1120 + tilt*scale*(depth if radial else height)
    bottom_gap = 540 if header else 530 if four else 230
    prop_gap = size*scale*(.28 if label == 'AA battery' else .34)
    h = round(max(2600, top + length*scale + bottom_gap + prop_gap))
    cy = top + length*scale/2
    if tiny and h < 2950:
        cy += (2950-h)/2
        h = 2950
    # For tall sheets Blender's orthographic scale follows the longer frame axis.
    ratio = (h/4000 + .29) / (1.18 * (1+tilt**2)**.5)
    return dict(title=title, package=code, orientation=orientation, tilt=tilt, frame_ratio=ratio, frame_width=1.32,
                pins=pins, sheet_mm=[w, h/scale], print_height=h, identifiers=identifiers(part),
                package_mm=[width, length], center_mm=[0, (h/2-cy)/scale],
                reference=label, reference_mm=size, reference_center_mm=[-.045*w, -h/(2*scale)])


def print_sheet(plan, path):
    from PIL import Image, ImageDraw, ImageFont
    h = plan['print_height']
    w = plan['sheet_mm'][0]
    scale = 4000/w
    paper = '#fffbef'
    im = Image.new('RGB', (4000, h), paper)
    draw = ImageDraw.Draw(im)
    ink, accent, teal = '#0c263d', '#af3715', '#006260'
    def font(size, mono=False):
        try:
            return ImageFont.truetype('consolab.ttf' if mono else 'segoeuib.ttf', size)
        except OSError:
            return ImageFont.truetype('DejaVuSansMono-Bold.ttf' if mono else 'DejaVuSans-Bold.ttf', size)

    def text(x, y, label, size, color=ink, anchor='lm', mono=False, limit=0):
        face = font(size, mono)
        if limit and face.getlength(label) > limit:
            face = font(int(size*limit/face.getlength(label)), mono)
        draw.text((x,y), label, font=face, fill=color, anchor=anchor,
                  stroke_width=1 if face.size < 115 else 0)

    # Drawing frame, centring marks and ruled title block.
    draw.rectangle((100,100,3900,h-100), outline=ink, width=10)
    for x in (1050,2000,2950):
        for y in (100,h-100):
            draw.line((x,y-40,x,y+40),ink,6)
    for x in (100,3900):
        draw.line((x-44,h/2,x+44,h/2),ink,6)
    draw.line((100,610,3900,610),ink,9)
    draw.line((650,100,650,610),ink,7)
    draw.line((650,370,3900,370),ink,6)
    draw.line((2820,100,2820,370),ink,6)
    draw.line((1900,370,1900,610),ink,6)
    # Oomlout solid symbol, 7:4 with two diameter-2 holes on 3-unit centres.
    draw.rounded_rectangle((165,235,584,474),radius=60,fill='#141414')
    for x in (285,465):
        draw.ellipse((x-60,295,x+59,414),fill=paper)
    ids = plan['identifiers']
    text(720,222,plan['title'],162,limit=2030)
    text(3360,227,plan['package'],105,ink,'mm',True,940)
    text(720,483,'oom.lt/'+ids['md5_6_alpha'],145,teal,mono=True,limit=1110)
    text(1960,482,'BIP39  '+ids['bip_39_4_word_space'],109,ink,mono=True,limit=1880)

    header = plan['orientation'] == 'header'
    width, length = plan['package_mm']
    cx, cy = plan['center_mm']
    cx, cy = 2000+cx*scale, h/2-cy*scale
    # Dimension across the physical envelope, with outward arrows on narrow parts.
    dim = f'{width:.2f}'.rstrip('0').rstrip('.')+' mm'
    y = 848
    narrow = width*scale < 760
    for sign in (-1,1):
        x = cx + sign*width*scale/2
        draw.line((x,y-65,x,cy-length*scale/2-47),ink,5)
        dx = sign*(67 if narrow else -67)
        draw.polygon([(x,y),(x+dx,y-17),(x+dx,y+17)],fill=ink)
        draw.line((x,y,x+sign*166 if narrow else cx+sign*268,y),ink,6)
    text(cx,y-4 if not narrow else y-100,dim,106,ink,'mm',True)
    pins = plan['pins']
    side_view = plan['orientation'] == 'side'
    for p in pins:
        side = p['side']
        sign = -1 if side in 'LT' else 1
        vertical = side in 'TB'
        # Draw a local horizontal strip and rotate it with its leader line.
        edge = (length if vertical else width) * scale/2
        pos = (p['x'] if vertical else p['y']) * scale
        if side_view:
            pos = length*.30*scale
            edge = abs(p['x'])*scale + 58
        if header:
            pitch = 2.54*scale
            # The symbol's generic Pin_N already includes its number.
            if pitch < 100:
                tag = Image.new('RGBA', (380, 110))
                ImageDraw.Draw(tag).text((12, 55), p['name'], font=font(int(.82*pitch), True),
                                         fill=ink, anchor='lm')
                tag = tag.transpose(Image.Transpose.ROTATE_90)
                im.paste(tag, (round(cx+pos-55), round(cy+edge+205)), tag)
            else:
                text(cx+pos, cy+edge+280, 'Pin', min(71, int(.5*pitch)), ink, 'mm', True)
                text(cx+pos, cy+edge+391, p['number'], 103, accent, 'mm', True)
            draw.line((cx+pos,cy+edge+30,cx+pos,cy+edge+195), teal, 8)
            continue
        space = (cy-960 if side == 'T' else h-cy-120 if vertical else 1810) - edge
        others = [q for q in pins if q['side'] == side]
        axis = 'x' if vertical else 'y'
        pitch = min([abs(p[axis]-q[axis])*scale for q in others if q != p] or [220])
        size = min(145 if len(pins) == 2 else 120 if len(pins) <= 8 else 89, int(.76*pitch))
        digits = max(len(q['number']) for q in pins)
        available = int(space-size*(1.95+.58*digits))
        if size < 57:
            raise UnsupportedLayout('Pins too dense for a readable sheet')
        strip = Image.new('RGBA', (int(space), 180))
        pen = ImageDraw.Draw(strip)
        direction = -sign if vertical else sign
        x = 0 if direction == 1 else strip.width-1
        pen.line((x+direction*18,90,x+direction*size*1.2,90),teal,8)
        pen.text((x+direction*(1.55+.29*digits)*size,89),p['number'],font=font(size,True),fill=accent,anchor='mm',stroke_width=1)
        face = font(size)
        label = Image.new('RGBA', (round(face.getlength(p['name']))+4,180))
        ImageDraw.Draw(label).text((2,87),p['name'],font=face,fill=ink,anchor='lm',stroke_width=1)
        if available < .68*label.width:
            raise UnsupportedLayout('Pin name too long for the available margin')
        if label.width > available:
            label = label.resize((available,180),Image.Resampling.LANCZOS)
        strip.alpha_composite(label, (strip.width-available if direction == 1 else available-label.width,0))
        if vertical:
            strip = strip.transpose(Image.Transpose.ROTATE_90)
            origin = (cx+pos-90, cy+sign*edge-(strip.height if sign < 0 else 0))
        else:
            origin = (cx+sign*edge-(strip.width if sign < 0 else 0), cy+pos-90)
        im.paste(strip, tuple(map(round,origin)), strip)
    if path is not None:
        im.save(path)

