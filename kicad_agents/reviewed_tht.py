"""Guarded adaptations of installed KiCad masters for reviewed THT packages.

All coordinates in mm, viewed from the component side. The reviewed registry
selects individual IDs. Never infer approval from an ID alone.
"""
import copy
import re

from kicad_agents import kicad_sexpr as sx

TERMINAL = 'TerminalBlock_4Ucon:TerminalBlock_4Ucon_1x02_P3.50mm_Horizontal'
HEADER = 'Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical'
SOT = 'Package_TO_SOT_SMD:SOT-23-5'
TO220 = 'Package_TO_SOT_THT:TO-220-3_Vertical'
EVIDENCE = {
    'dilb_socket': 'JLCPCB-linked 10052485, sheet 1. Recommended 1.00 mm holes. Confirm supplied socket before manufacture.',
    '4ucon_1443': '4UCON order drawing, recommended PCB layout. 3.5 mm pitch, 1.4 mm finished holes.',
    '4ucon_1406': '4UCON order drawing, recommended PCB layout. 5 mm pitch, 1.3 mm finished holes.',
    'header_3row': 'Generic header per Hanxia HX PZ2.54-3xNP ZZ, p.1. 1.02 mm nominal holes.',
    'header_3row_ra': 'Generic header per HCTL PZ254-3-N-W-2.5-XX, L15.54. 1.02 mm nominal holes.',
}


def check_stock_dip(part, selections):
    # Refuse stale pre-policy overrides even if a working file missed population.
    if (selections.get('machine_solder') or '').startswith('Package_DIP:DIP-') and (
            part.get('taxonomy_2') == 'ic' and part.get('kicad_land_pattern')):
        raise ValueError('Use stock KiCad DIP geometry. Repopulate the exact IC first.')


def spec(key):
    """Return pattern, count, field/geometry master. Restrict special layouts to reviewed sizes."""
    if key == 'electronic_ic_comparator_quad_differential_comparator_pdip_14_texas_instruments_lm239n':
        return 'ti_n14', 14, 'Package_DIP:DIP-14_W7.62mm'
    if key.endswith(tuple('_dip_14_texas_instruments_' + code for code in (
            'lf347n', 'lm224n', 'lm348n', 'cd4082be', 'cd4072be', 'cd4013be', 'cd4069ube',
            'cd4047be', 'cd4081be', 'cd4011be', 'cd4001be', 'cd4071be', 'cd4066be'))):
        return 'ti_n14', 14, 'Package_DIP:DIP-14_W7.62mm'
    if key.endswith(tuple('_dip_6_onsemi_' + code for code in (
            '4n33m', '4n25m', '4n35m', 'moc3021m', 'moc3023m'))):
        return 'on_dip6', 6, 'Package_DIP:DIP-6_W7.62mm'
    for pitch, colour, start, first, pattern in (
            ('3_5', 'green', 19694, 16, '4ucon_1443'), ('5', 'blue', 17575, 17, '4ucon_1406')):
        match = re.fullmatch(f'electronic_connector_terminal_block_{pitch}_mm_pitch_through_hole_'
                             rf'(\d+)_pin_{colour}_4ucon_technology_(\d+)', key)
        if match:
            n, code = map(int, match.groups())
            if first <= n <= 24 and code == start + n:
                return pattern, n, TERMINAL
    for n in (14, 16, 18, 20, 32, 40):
        width = '7.62' if n <= 20 else '15.24'
        if key == (f'electronic_connector_ic_socket_2_54_mm_pitch_through_hole_{n}_pin_'
                   + width.replace('.', '_') + '_mm_row_spacing'):
            return 'dilb_socket', n, f'Package_DIP:DIP-{n}_W{width}mm_Socket'
    prefix = 'electronic_connector_header_2_54_mm_pitch_through_hole_'
    if key == prefix + 'right_angle_triple_row_9_pin':
        return 'header_3row_ra', 9, HEADER
    for n in (6, 9, 12, 15, 18, 21, 24, 63):
        if key == prefix + f'triple_row_{n}_pin':
            return 'header_3row', n, HEADER
    return None


def symbol_variant(key):
    if key.endswith(('_dip_14_texas_instruments_cd4072be', '_dip_14_texas_instruments_cd4082be')):
        return 'ti_dual_four_input_nc'
    if key.endswith('_dip_6_onsemi_4n33m'):
        return 'on_4n33m'
    if key.endswith('_triple_row_63_pin'):
        return 'three_banks_21'
    if key.endswith(('_tps79318dbvr', '_tps79330dbvr', '_tps793285dbvr')):
        return 'tps793_fixed'
    return None


def position_logic_fields(symbol, key, source):
    """Keep long catalogue values off the gate, alternate body and power unit."""
    if key.endswith(('_toshiba_tc7su04f_lf', '_toshiba_tc7s32f')) and source in (
            '74xGxx:74LVC1GU04', '74xGxx:74LVC1G32'):
        height = 12.7
    elif '_dip_14_texas_instruments_cd' in key and spec(key) and source.startswith(
            ('4xxx:', '4xxx_IEEE:', 'Analog_Switch:')):
        height = 30.48 if source == '4xxx:4047' else 10.16
    else:
        return
    for prop in sx.children(symbol, 'property'):
        if prop[1] not in ('Reference', 'Value'):
            continue
        y = height if prop[1] == 'Reference' else -height
        # The separate power unit on these gates extends to ±12.7 mm.
        # Keep the fields to one side of its vertical VDD and VSS pins.
        beside_supply = height == 10.16 and source.startswith('4xxx:')
        x = '2.54' if beside_supply else '0'
        sx.child(prop, 'at')[1:3] = [sx.Atom(x), sx.Atom(str(y))]
        effects = sx.child(prop, 'effects')
        justify = sx.child(effects, 'justify')
        if justify:
            effects.remove(justify)
        if beside_supply:
            effects.append(sx.parse('(justify left)'))


def adapt_symbol(symbol, key, variant, source):
    if variant != symbol_variant(key):
        raise ValueError('Wrong part for symbol adaptation')
    units = sx.children(symbol, 'symbol')
    pins = [p for unit in units for p in sx.children(unit, 'pin')]
    if variant == 'three_banks_21' and source == 'Connector_Generic:Conn_01x21':
        if len(units) != 1 or [int(sx.value(p, 'number')) for p in pins] != list(range(1, 22)):
            raise ValueError('Expected KiCad 21-position connector')
        # One symbol unit per column, matching the catalogue row-major order.
        symbol.remove(units[0])
        for column in range(3):
            unit = copy.deepcopy(units[0])
            unit[1] = sx.q(f'{key}_{column + 1}_1')
            for i, pin in enumerate(sx.children(unit, 'pin')):
                number = 3 * i + column + 1
                sx.child(pin, 'number')[1] = sx.q(str(number))
                sx.child(pin, 'name')[1] = sx.q(f'Pin_{number}')
            symbol.append(unit)
    elif variant == 'ti_dual_four_input_nc' and source == (
            '4xxx:4072' if key.endswith('4072be') else '4xxx_IEEE:4082'):
        if {int(sx.value(p, 'number')) for p in pins} != set(range(1, 15)) - {6, 8}:
            raise ValueError('Unexpected NC pins on four-input master')
        power, = [u for u in units if any(sx.value(p, 'number') == '14' for p in sx.children(u, 'pin'))]
        if source == '4xxx_IEEE:4082':
            # This master puts the gate operator on the vertical supply labels.
            operator, = [t for t in sx.children(power, 'text') if t[1] == '&']
            sx.child(operator, 'at')[1] = sx.Atom('2.54')
            for pin in sx.children(power, 'pin'):
                if sx.value(pin, 'number') in ('7', '14'):
                    effects = sx.child(sx.child(pin, 'name'), 'effects')
                    sx.child(sx.child(effects, 'font'), 'size')[1:3] = [sx.Atom('0.9'), sx.Atom('0.9')]
        for n, x in ((6, -2.54), (8, 2.54)):
            y = -7.62 if source == '4xxx:4072' else -5.08
            power.append(sx.parse(f'(pin no_connect line (at {x} {y} 90) (length 0) (hide yes) '
                                  f'(name "NC" (effects (font (size 1 1)))) (number "{n}" (effects (font (size 1 1)))))'))
    elif variant == 'tps793_fixed' and source == 'Regulator_Linear:' + key.split('_')[-1][:-4].upper() + '-EP':
        pin, = [p for p in pins if sx.value(p, 'number') == '4' and sx.value(p, 'name') == 'BP']
        sx.child(pin, 'name')[1] = sx.q('NR' if '793285' in key else 'NR/NC')
        pin[1] = sx.Atom('passive')
    elif variant == 'on_4n33m' and source == 'Isolator:4N35':
        # Use an explicit functional block so a single-transistor graphic
        # cannot misrepresent this Darlington optocoupler.
        for prop in sx.children(symbol, 'property'):
            if prop[1] in ('Reference', 'Value'):
                # The stock fields sit on the top edge of the larger block.
                sx.child(prop, 'at')[1:3] = [sx.Atom('-7.62'), sx.Atom(
                    '7.62' if prop[1] == 'Reference' else '-7.62')]
        for u in units:
            symbol.remove(u)
        block = sx.parse(f'(symbol "{key}_1_1" (rectangle (start -7.62 5.08) (end 7.62 -5.08) '
                         '(stroke (width 0.254) (type default)) (fill (type background))) '
                         '(text "Darlington" (at 0 0 0) (effects (font (size 1 1)))))')
        for n, name in enumerate(('A', 'K', 'NC', 'E', 'C', 'B'), 1):
            x, y, angle = (-10.16, (2-n)*2.54, 0) if n < 4 else (10.16, (n-5)*2.54, 180)
            kind = 'no_connect' if n == 3 else 'passive'
            block.append(sx.parse(f'(pin {kind} line (at {x} {y} {angle}) (length 2.54) '
                                  f'(name "{name}" (effects (font (size 1 1)))) (number "{n}" (effects (font (size 1 1)))))'))
        symbol.append(block)
    else:
        raise ValueError('Unsupported source for reviewed symbol')


def dip(master, pattern, count):
    width = 15.24 if count > 20 else 7.62
    span = round((count//2 - 1)*2.54, 2)
    pads = sx.children(master, 'pad')
    expected = {str(n): (0 if n <= count//2 else width, round(min(n-1, count-n)*2.54, 2))
                for n in range(1, count + 1)}
    if (len(pads) != count or any(p[2] != 'thru_hole' or float(sx.value(p, 'drill')) != .8 or
            list(map(float, sx.child(p, 'size')[1:3])) != [1.6, 1.6] for p in pads)
            or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected):
        raise ValueError('Changed DIP pad layout')
    if pattern in ('ti_n14', 'on_dip6'):
        return master
    result = copy.deepcopy(master)
    rect, = [x for x in result[2:] if isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd']
    if sx.tag(rect) != 'fp_rect':
        raise ValueError('Expected rectangular DIP courtyard')
    # Symmetric end extension about the pad array, including a margin
    # beyond the maximum moulding. Never reduce an installed courtyard.
    end = side = 1.75
    for tag, op, x, y in [('start', min, -side, -end), ('end', max, width+side, span+end)]:
        point = sx.child(rect, tag)
        point[1:3] = [sx.Atom(str(round(op(float(old), v), 3))) for old, v in zip(point[1:3], (x, y))]
    if pattern == 'dilb_socket':
        for pad in sx.children(result, 'pad'):
            sx.child(pad, 'drill')[1] = sx.Atom('1.0')
    return result


def connector(master, pattern, count):
    # KiCad supplies the footprint properties only. Never inherit a 2-pin model.
    result = [copy.deepcopy(x) for x in master if not isinstance(x, list)
              or sx.tag(x) in ('version', 'generator', 'layer', 'attr', 'property')]
    result.append(sx.parse(f'(descr "{EVIDENCE[pattern]}")'))
    header = pattern.startswith('header_')
    if header:
        span = round((count//3-1)*2.54, 2)
        positions = [(2.54*(i % 3), 2.54*(i//3)) for i in range(count)]
        drill, copper = 1.02, 1.7
        left, top, right, bottom = -1.21, -1.27, 6.29, span+1.27
        if pattern == 'header_3row_ra':
            # L15.54 is measured from the outer edge of the 0.64 square tail.
            left, right = -1.2, 15.54 - .32
    else:
        green = pattern == '4ucon_1443'
        pitch, drill, copper = (3.5, 1.4, 2.5) if green else (5, 1.3, 2.6)
        positions = [(i*pitch, 0) for i in range(count)]
        left, top, right, bottom = ((-2.15, -3.9, positions[-1][0]+1.75, 3.5) if green
                                    else (-3, -4.2, positions[-1][0]+3, 3.4))
    for i, (x, y) in enumerate(positions, 1):
        shape = 'rect' if i == 1 else 'circle'
        result.append(sx.parse(f'(pad "{i}" thru_hole {shape} (at {x:.3f} {y:.3f}) '
                               f'(size {copper} {copper}) (drill {drill}) (layers "*.Cu" "*.Mask"))'))
    for layer, margin, stroke in [('F.Fab', 0, .1), ('F.SilkS', .12, .12), ('F.CrtYd', .6, .05)]:
        result.append(sx.parse(f'(fp_rect (start {left-margin:.3f} {top-margin:.3f}) '
                               f'(end {right+margin:.3f} {bottom+margin:.3f}) '
                               f'(stroke (width {stroke}) (type default)) (fill no) (layer "{layer}"))'))
    for prop in sx.children(result, 'property'):
        if prop[1] in ('Reference', 'Value'):
            y = bottom + 1.25 if prop[1] == 'Value' else top - 1.25
            sx.child(prop, 'at')[1:3] = [sx.Atom(f'{(left+right)/2:.3f}'), sx.Atom(str(y))]
    return result


def footprint(master, key, pattern, source):
    layout = spec(key)
    if not layout or (pattern, source) != (layout[0], layout[2]):
        raise ValueError(f'Unexpected part or master for {pattern}')
    if pattern in ('ti_n14', 'on_dip6', 'dilb_socket'):
        return dip(master, pattern, layout[1])
    return connector(master, pattern, layout[1])


def connector_details(part, key, pattern, count, url):
    """Keep generic catalogue geometry distinct from supplier identities."""
    # Source PDFs were imported with provenance. The regular build resolves
    # oomp_datasheet_common_with after population restores shared PDF owners.
    copies = part.setdefault('file_copy', [])
    if not any(item.get('file_destination') == 'datasheet.pdf' for item in copies):
        copies.append(dict(file_source=f'parts_source/{key}/datasheet.pdf',
                           file_destination='datasheet.pdf'))
    note = EVIDENCE[pattern]
    if pattern.startswith('4ucon_'):
        green = pattern == '4ucon_1443'
        pitch, depth, height, hole = (3.5, 7.4, 8.6, 1.4) if green else (5, 7.6, 10, 1.3)
        length = round(count*pitch + (.4 if green else 1), 2)
        note += ' Pin 1 left viewed from wire entry, entry towards +Y. Check mating and tool clearance.'
        part.setdefault('connector_dimensions_mm', {}).update(pcb_hole_diameter=hole, height=height)
        part['dimensions_mm'] = dict(length=length, width=depth, height=height)
        part['research_notes'] = [note]
        part['package_drawing'] = {
            'body': [length, depth], 'overall': [length, depth],
            'pins': [[str(i+1), 'top', round((i-(count-1)/2)*pitch + (.2 if green else 0), 3),
                      .2 if green else .4, hole, hole] for i in range(count)]}
        document = '4UCON drawing ' + key.split('_')[-1]
    elif pattern == 'dilb_socket':
        width = 10.16 if count <= 20 else 17.78
        part['dimensions_mm'] = dict(length=round(count*1.27, 2), width=width, height=5.1)
        document = 'Distributor reference DILB assembly 10052485, sheet 1'
        note += ' Counterclockwise top view. Supplier equivalence to the DILB drawing is unconfirmed.'
    else:
        angled = pattern == 'header_3row_ra'
        length = round(count//3 * 2.54 - (0 if angled else .02), 2)
        document = 'HCTL PZ254-3-N-W-2.5-XX' if angled else 'Hanxia HX PZ2.54-3xNP ZZ'
        note += ' Generic OOMP numbering across three columns from top left. Verify mating orientation.'
        if count == 63:
            note += ' Series table row 21, single 2.5 mm insulator. C53452629 has a different 5 mm insulator.'
        part.setdefault('header_dimensions_mm', {}).update(plastic_width_across_rows=7.5, plastic_length=length)
        part['dimensions_mm'] = dict(length=length, width=15.54 if angled else 7.5)
        drawing = part.setdefault('package_drawing', {})
        drawing.update(body=[2.5 if angled else 7.5, length], overall=[15.54 if angled else 7.5, length])
        if angled:
            drawing['body_offset'] = [5.43, 0]
    part['dimension_reference'] = dict(document=document, datasheet_url=url, pages=[1], notes=note)
    part['kicad_assembly_note'] = note

