"""Build per-part assets and installable OOMP libraries from official masters.

Uses only local files. Missing or conflicting masters are recorded for review;
hand-solder pads are never synthesized by scaling a machine-solder footprint.
"""

import argparse
import copy
import hashlib
import json
import os
import re
import sys
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import yaml

from kicad_agents import kicad_sexpr as sx
from kicad_agents.run_error_report import log_run_error
from working_oomp_populate_kicad import add_kicad_details


def write_changed(path, content):
    path = Path(path)
    data = content.encode('utf-8') if isinstance(content, str) else content
    if not path.is_file() or path.read_bytes() != data:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def write_report(path, data):
    write_changed(Path(path).with_suffix('.json'), json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    write_changed(Path(path).with_suffix('.yaml'), yaml.safe_dump(data, sort_keys=False, allow_unicode=True))


def retire_obsolete(output, old_files, new_files):
    """Archive previously generated assets no longer in the active manifest."""
    output = Path(output).resolve()
    for relative in sorted(set(old_files) - set(new_files)):
        target = (output / relative).resolve()
        if not target.is_relative_to(output):
            raise ValueError('Invalid path in previous generated-asset manifest')
        if target.is_file():
            payload = target.read_bytes()
            checksum = hashlib.sha256(payload).hexdigest()
            archive = output / 'previous_generated' / checksum / relative
            write_changed(archive, payload)
            target.unlink()


def find_kicad_root(configured=None):
    if configured or os.environ.get('OOMP_KICAD_ROOT'):
        candidates = [Path(configured or os.environ['OOMP_KICAD_ROOT'])]
    else:
        from kicad_agents.kicad_cli import installation_directories
        candidates = installation_directories()
    for candidate in candidates:
        legacy_libraries = candidate / 'share/kicad/symbols'
        current_libraries = candidate / 'share/symbols'
        if (legacy_libraries.is_dir() or current_libraries.is_dir()) and (candidate / 'bin/kicad-cli.exe').is_file():
            return candidate.resolve()
    raise FileNotFoundError('Official KiCad libraries not found; set OOMP_KICAD_ROOT to the KiCad installation directory.')


def rename_symbol(symbol, name):
    result = copy.deepcopy(symbol)
    result[1] = sx.q(name)
    for unit in sx.children(result, 'symbol'):
        suffix = re.search(r'_\d+_\d+$', str(unit[1]))
        if not suffix:
            raise ValueError(f'Unrecognised symbol unit name: {unit[1]}')
        unit[1] = sx.q(name.split(':')[-1] + suffix[0])
    return result


def add_nexperia_4066_exposed_land(symbol):
    """Expose the optional SOT762-1 land as passive pin 15 (datasheet fig. 6)."""
    units = sx.children(symbol, 'symbol')
    pins = [pin for unit in units for pin in sx.children(unit, 'pin')]
    numbers = [str(sx.child(pin, 'number')[1]) for pin in pins]
    if len(numbers) != 14 or set(numbers) != {str(i) for i in range(1, 15)}:
        raise ValueError('74HC4066 exposed-land symbol requires the 14-pin switch master')
    power_units = [unit for unit in units if {str(sx.child(pin, 'number')[1])
                   for pin in sx.children(unit, 'pin')} == {'7', '14'}]
    if len(power_units) != 1:
        raise ValueError('74HC4066 exposed-land symbol requires a unique power unit')
    power_units[0].append(sx.parse('(pin passive line (at 5.08 0 180) (length 2.54) '
                                    '(name "EP_float_or_VCC" (effects (font (size 1.27 1.27)))) '
                                    '(number "15" (effects (font (size 1.27 1.27)))))'))
    return symbol


def remap_pin_numbers(symbol, footprints, remap):
    """Apply a documented permutation to both symbol pins and footprint pads."""
    mapping = remap['numbers']
    pins = [pin for unit in sx.children(symbol, 'symbol') for pin in sx.children(unit, 'pin')]
    pin_numbers = [str(sx.child(pin, 'number')[1]) for pin in pins]
    if len(pin_numbers) != len(set(pin_numbers)) or set(pin_numbers) != set(mapping):
        raise ValueError('Pin remap does not exactly cover the master symbol pins')
    for footprint in footprints:
        pads = sx.children(footprint, 'pad')
        pad_numbers = [str(pad[1]) for pad in pads if str(pad[1])]
        if set(pad_numbers) != set(mapping):
            raise ValueError('Pin remap does not exactly cover the master footprint pads')
    for pin in pins:
        number = sx.child(pin, 'number')
        number[1] = sx.q(mapping[str(number[1])])
    for footprint in footprints:
        for pad in sx.children(footprint, 'pad'):
            if str(pad[1]):
                pad[1] = sx.q(mapping[str(pad[1])])


def kemet_1210_high_capacitance_land_pattern(master):
    """Apply KEMET C1006_X5R p. 9's 1210 >=22 uF recommended lands.

    Retain the verified master body and 3D model. Remove its short silkscreen
    strokes because they intersect the larger lands; enlarge the courtyard.
    """
    result = copy.deepcopy(master)
    pads = sx.children(result, 'pad')
    if (len(pads) != 2 or {str(p[1]) for p in pads} != {'1', '2'}
            or any(str(p[2]) != 'smd' or sx.child(p, 'at') is None
                   or sx.child(p, 'size') is None for p in pads)):
        raise ValueError('KEMET land pattern requires the verified two-pad SMD master')
    for pad in pads:
        at, size = sx.child(pad, 'at'), sx.child(pad, 'size')
        at[1:3] = [sx.Atom('-1.4' if str(pad[1]) == '1' else '1.4'), sx.Atom('0')]
        size[1:3] = [sx.Atom('1.4'), sx.Atom('2.8')]
        pad[3] = sx.Atom('rect')
        pad[:] = [item for item in pad if sx.tag(item) != 'roundrect_rratio']
    result[:] = [item for item in result if not (sx.tag(item) == 'fp_line'
                 and sx.value(item, 'layer') == 'F.SilkS')]
    courtyard = [item for item in sx.children(result, 'fp_rect') if sx.value(item, 'layer') == 'F.CrtYd']
    if len(courtyard) != 1:
        raise ValueError('KEMET land pattern requires a rectangular master courtyard')
    sx.child(courtyard[0], 'start')[1:3] = [sx.Atom('-2.4'), sx.Atom('-1.7')]
    sx.child(courtyard[0], 'end')[1:3] = [sx.Atom('2.4'), sx.Atom('1.7')]
    return result


def kemet_0603_x5r_land_pattern(master):
    """Use the identical 0603 density B lands in C1006 p. 9 and C1003 p. 12."""
    result = copy.deepcopy(master)
    pads = sx.children(result, 'pad')
    if (len(pads) != 2 or {str(p[1]) for p in pads} != {'1', '2'}
            or any(str(p[2]) != 'smd' or sx.child(p, 'at') is None
                   or sx.child(p, 'size') is None for p in pads)):
        raise ValueError('KEMET 0603 land pattern requires a two-pad SMD master')
    for pad in pads:
        sx.child(pad, 'at')[1:3] = [sx.Atom('-0.8' if str(pad[1]) == '1' else '0.8'), sx.Atom('0')]
        sx.child(pad, 'size')[1:3] = [sx.Atom('0.95'), sx.Atom('1.0')]
        pad[3] = sx.Atom('rect')
        pad[:] = [item for item in pad if sx.tag(item) != 'roundrect_rratio']
    courtyard = [item for item in sx.children(result, 'fp_rect') if sx.value(item, 'layer') == 'F.CrtYd']
    if len(courtyard) != 1:
        raise ValueError('KEMET 0603 land pattern requires a rectangular master courtyard')
    sx.child(courtyard[0], 'start')[1:3] = [sx.Atom('-1.55'), sx.Atom('-0.75')]
    sx.child(courtyard[0], 'end')[1:3] = [sx.Atom('1.55'), sx.Atom('0.75')]
    return result


def diodes_sot23_ds36196_land_pattern(master):
    """Use Diodes DS36196 p. 5's SOT-23 suggested reflow lands."""
    result = copy.deepcopy(master)
    pads = sx.children(result, 'pad')
    if (len(pads) != 3 or {str(p[1]) for p in pads} != {'1', '2', '3'}
            or any(str(p[2]) != 'smd' or sx.child(p, 'at') is None
                   or sx.child(p, 'size') is None for p in pads)):
        raise ValueError('Diodes SOT-23 land pattern requires the verified three-pad SMD master')
    positions = {'1': ('-1', '-0.95'), '2': ('-1', '0.95'), '3': ('1', '0')}
    for pad in pads:
        x, y = positions[str(pad[1])]
        sx.child(pad, 'at')[1:3] = [sx.Atom(x), sx.Atom(y)]
        sx.child(pad, 'size')[1:3] = [sx.Atom('0.9'), sx.Atom('0.8')]
        pad[3] = sx.Atom('rect')
        pad[:] = [item for item in pad if sx.tag(item) != 'roundrect_rratio']
    return result


def worldsemi_ws2812b_mini_v6_land_pattern(master):
    """Apply Worldsemi V1.3 p. 2's oval lands to the matching four-pad master."""
    result = copy.deepcopy(master)
    pads = sx.children(result, 'pad')
    master_x = {'1': -1.64, '2': -1.64, '3': 1.64, '4': 1.64}
    master_y = {'1': -0.89, '2': 0.89, '3': 0.89, '4': -0.89}
    if (len(pads) != 4 or {str(pad[1]) for pad in pads} != set(master_x)
            or any(pad[2] != 'smd' or sx.child(pad, 'size') is None
                   or tuple(map(float, (sx.child(pad, 'at') or [])[1:]))
                   != (master_x[str(pad[1])], master_y[str(pad[1])]) for pad in pads)):
        raise ValueError('Worldsemi V6 land pattern requires the reviewed four-pad orientation')
    for pad in pads:
        sx.child(pad, 'at')[1] = sx.Atom('-1.565' if master_x[str(pad[1])] < 0 else '1.565')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.8'), sx.Atom('1')]
        pad[3] = sx.Atom('oval')
        pad[:] = [item for item in pad if sx.tag(item) != 'roundrect_rratio']
    result[:] = [item for item in result if not (sx.tag(item) in ('fp_line', 'fp_rect')
                 and sx.value(item, 'layer') == 'F.CrtYd')]
    # Allow at least 0.25 mm around the lands and the stated body-axis maximum.
    result.append(sx.parse('(fp_rect (start -2.72 -2.23) (end 2.72 2.23) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def opsco_ec15_land_pattern(master):
    """Replace the larger SK6805 package with SK6805-EC15-001 A/1 pp. 4-5."""
    pads = sx.children(master, 'pad')
    # After remapping, check the original topology before replacing the geometry.
    positions = {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:])) for p in pads}
    if (len(pads) != 4 or any(p[2] != 'smd' for p in pads) or positions != {
            '3': (-1, -.65), '4': (-1, .65), '1': (1, .65), '2': (1, -.65)}):
        raise ValueError('EC15 requires the reviewed remapped SK6805 pads')
    # Keep only library metadata and fields. No PLCC outline, marks or model apply.
    result = copy.deepcopy(master[:2] + [node for node in master[2:] if sx.tag(node) in
                           ('version', 'generator', 'generator_version', 'layer', 'property', 'attr')])
    result.append(sx.parse('(descr "OPSCO SK6805-EC15 1.5x1.5mm, SK6805-EC15-001 A/1 pp. 4-5")'))
    for layer, edge, width in [('F.CrtYd', '1.05', '0.05'), ('F.Fab', '0.75', '0.1')]:
        result.append(sx.parse(f'(fp_rect (start -{edge} -{edge}) (end {edge} {edge}) '
                               f'(stroke (width {width}) (type solid)) (fill none) (layer "{layer}"))'))
    # Pin 1 at bottom left in the manufacturer's top view.
    result.append(sx.parse('(fp_poly (pts (xy -1.05 0.475) (xy -1.35 0.275) (xy -1.35 0.675)) '
                           '(stroke (width 0.1) (type solid)) (fill solid) (layer "F.SilkS"))'))
    for number, x, y in [('1', '-0.475', '0.475'), ('2', '0.475', '0.475'),
                         ('3', '0.475', '-0.475'), ('4', '-0.475', '-0.475')]:
        result.append(sx.parse(f'(pad "{number}" smd rect (at {x} {y}) (size 0.55 0.55) '
                               '(layers "F.Cu" "F.Paste" "F.Mask"))'))
    return result


def te_1776275_2_land_pattern(master):
    """BUCHANAN 1308389 p. 96. Reuse only the verified horizontal THT pads and fields."""
    pads = sx.children(master, 'pad')
    if (len(pads) != 2 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:])) for p in pads}
            != {'1': (0, 0), '2': (3.5, 0)}
            or any(p[2] != 'thru_hole' or float(sx.value(p, 'drill')) != 1.2
                   or list(map(float, sx.child(p, 'size')[1:])) != [2.4, 2.4] for p in pads)):
        raise ValueError('TE 1776275-2 requires the reviewed 3.5 mm horizontal through-hole master')
    result = copy.deepcopy(master[:2] + [node for node in master[2:] if sx.tag(node) in
                           ('version', 'generator', 'generator_version', 'layer', 'property', 'attr', 'pad')])
    result.append(sx.parse('(descr "TE 1776275-2, 3.5 mm pitch, side entry, BUCHANAN 1308389 p. 96")'))
    # Viewed from above with the wire ports towards +Y. Allow the 0.5 mm
    # interlock at the left and a further 0.5 mm clearance around the envelope.
    for layer, start, end, width in [('F.Fab', '-1.75 -3.4', '5.25 3.6', '0.1'),
                                    ('F.SilkS', '-2.37 -3.52', '5.37 3.72', '0.12'),
                                    ('F.CrtYd', '-2.75 -3.9', '5.75 4.1', '0.05')]:
        result.append(sx.parse(f'(fp_rect (start {start}) (end {end}) '
                               f'(stroke (width {width}) (type solid)) (fill none) (layer "{layer}"))'))
    for x in (0, 3.5):
        result.append(sx.parse(f'(fp_line (start {x-1} 3.38) (end {x+1} 3.38) '
                               '(stroke (width 0.3) (type solid)) (layer "F.SilkS"))'))
    result.append(sx.parse('(fp_poly (pts (xy -1.65 0) (xy -2 -0.3) (xy -2 0.3)) '
                           '(stroke (width 0.1) (type solid)) (fill solid) (layer "F.SilkS"))'))
    return result


KF235_ID = 'electronic_connector_terminal_block_5_mm_pitch_through_hole_2_pin_kf235_5_0_2p'
KF235_PATTERN = 'kefa_kf235_5_0_2p'
KENTO_ID = 'electronic_led_3528_red_clear_hubei_kento_elec_3528_r'
KENTO_PATTERN = 'kento_3528r'
KENTO_TEMPLATE = 'LED_SMD:LED_PLCC-2_3.4x3.0mm_AK'
DUAL_VARIANT_PATTERNS = ('te_1776275_2', KF235_PATTERN, KENTO_PATTERN)


def check_kento_selection(part_id, part, selections):
    pattern = part.get('kicad_land_pattern')
    if part_id != KENTO_ID and pattern != KENTO_PATTERN:
        return
    if (part_id != KENTO_ID or pattern != KENTO_PATTERN
            or part.get('part_number_manufacturer') != '3528R'
            or selections.get('symbol') != 'Device:LED'
            or any(selections.get(k) != KENTO_TEMPLATE for k in ('machine_solder', 'hand_solder'))
            or (part.get('kicad_pin_remap') or {}).get('numbers') != {'1': '2', '2': '1'}):
        raise ValueError('KENTO 3528R requires the reviewed pads and anode 1, cathode 2 pin map')


def kento_land_pattern(master, symbol):
    """KT-3528 pp. 2 and 7. Keep only the KiCad header and text fields."""
    pins = {sx.value(pin, 'number'): sx.value(pin, 'name')
            for unit in sx.children(symbol, 'symbol') for pin in sx.children(unit, 'pin')}
    pads = sx.children(master, 'pad')
    if (pins != {'1': 'A', '2': 'K'} or len(pads) != 2 or any(p[2] != 'smd' for p in pads)
            or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads}
            != {'1': (-1.5, 0), '2': (1.5, 0)}):
        raise ValueError('Unexpected KENTO 3528R pin or pad orientation after remapping')
    result = copy.deepcopy(master[:2] + [n for n in master[2:] if sx.tag(n) in
                           ('version', 'generator', 'generator_version', 'layer', 'attr')])
    result.append(sx.parse('(descr "KENTO 3528R, 3.5 x 2.8 mm, anode 1, marked cathode 2")'))
    result.extend(copy.deepcopy([p for p in sx.children(master, 'property') if p[1] in ('Reference', 'Value')]))
    # Pad centres are half of the 1.50 mm gap plus half of a 1.40 mm pad.
    for pad in pads:
        x = '-1.45' if pad[1] == '1' else '1.45'
        result.append(sx.parse(f'(pad "{pad[1]}" smd rect (at {x} 0) (size 1.4 2.6) '
                               '(layers "F.Cu" "F.Paste" "F.Mask"))'))
    result.append(sx.parse('(fp_rect (start -2.4 -1.65) (end 2.4 1.65) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    # Top view, chamfer at bottom right. The silk bar marks the cathode.
    for layer, width, points in (
        ('F.Fab', 0.1, ['-1.75 -1.4', '1.75 -1.4', '1.75 0.8', '1.15 1.4', '-1.75 1.4', '-1.75 -1.4']),
        ('F.SilkS', 0.12, ['-1.75 -1.6', '2.45 -1.6', '2.45 1.6', '-1.75 1.6']),
    ):
        for start, end in zip(points, points[1:]):
            result.append(sx.parse(f'(fp_line (start {start}) (end {end}) '
                                   f'(stroke (width {width}) (type solid)) (layer "{layer}"))'))
    return result


def check_kf235_selection(part_id, part, selections):
    pattern = part.get('kicad_land_pattern')
    if part_id != KF235_ID and pattern != KF235_PATTERN:
        return
    if part_id == KF235_ID and part.get('kicad_review_blocked'):
        return
    template = 'TerminalBlock_Phoenix:TerminalBlock_Phoenix_PT-1,5-2-5.0-H_1x02_P5.00mm_Horizontal'
    if (part_id != KF235_ID or pattern != KF235_PATTERN
            or part.get('part_number_manufacturer') != 'KF235-5.0-2P'
            or selections.get('symbol') != 'Connector_Generic:Conn_01x02'
            or any(selections.get(k) != template for k in ('machine_solder', 'hand_solder'))
            or part.get('kicad_pin_remap')):
        raise ValueError('KF235-5.0-2P requires the reviewed four-hole pattern for both variants')


def kf235_land_pattern(master):
    """KEFA KF235-5.0 Rev A p. 1. Only the header and text fields come from KiCad."""
    pads = sx.children(master, 'pad')
    if (len(pads) != 2 or any(p[2] != 'thru_hole' for p in pads)
            or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:])) for p in pads}
            != {'1': (0, 0), '2': (5, 0)}):
        raise ValueError('Unexpected KF235 field template')
    result = copy.deepcopy(master[:2] + [n for n in master[2:] if sx.tag(n) in
                           ('version', 'generator', 'generator_version', 'layer', 'attr')])
    result.append(sx.parse('(descr "KEFA KF235-5.0-2P, spring terminal, side entry, Rev A p. 1")'))
    for field in sx.children(master, 'property'):
        if field[1] in ('Reference', 'Value'):
            prop = copy.deepcopy(field)
            sx.child(prop, 'at')[1:3] = ['0', '-7' if prop[1] == 'Reference' else '8.65']
            result.append(prop)
    # Top view, ports towards +Y. The Soldered boards number the right pair 1.
    # Right wall 3.00 beyond the right pair, rear wall 3.05 behind the rear row.
    for layer, start, end, width in [('F.Fab', '-6 -5.55', '5.5 7.15', '0.1'),
                                    ('F.SilkS', '-6.12 -5.67', '5.62 7.27', '0.12'),
                                    ('F.CrtYd', '-6.5 -6.05', '6 7.65', '0.05')]:
        result.append(sx.parse(f'(fp_rect (start {start}) (end {end}) '
                               f'(stroke (width {width}) (type solid)) (fill none) (layer "{layer}"))'))
    for number, x in ((1, 2.5), (2, -2.5)):
        for y in (-2.5, 2.5):
            result.append(sx.parse(f'(pad "{number}" thru_hole circle (at {x} {y}) '
                                   '(size 2 2) (drill 1.2) (layers "*.Cu" "*.Mask"))'))
        result.append(sx.parse(f'(fp_line (start {x-1} 6.9) (end {x+1} 6.9) '
                               '(stroke (width 0.3) (type solid)) (layer "F.SilkS"))'))
    result.append(sx.parse('(fp_poly (pts (xy 4.4 0) (xy 5 0.5) (xy 5 -0.5)) '
                           '(stroke (width 0.1) (type solid)) (fill solid) (layer "F.SilkS"))'))
    return result


def symbol_signature(symbol):
    result = rename_symbol(symbol, 'comparison')
    # Placement fields, descriptive fields and footprint choices are instance
    # metadata. Pins, graphics, units and electrical flags must match exactly.
    result = [item for item in result if sx.tag(item) not in ['property', 'uuid', 'extends']]
    return sx.canonical(result)


class Masters:
    def __init__(self, root=None):
        self.root = find_kicad_root(root)
        self.library_root = self.root / 'share/kicad'
        if not (self.library_root / 'symbols').is_dir():
            self.library_root = self.root / 'share'
        self.symbols = {}
        self.symbol_signatures = {}

    def prepare_symbol_signatures(self, symbols):
        """Let KiCad itself normalise old syntax, implicit defaults and '~' names.

        This is a format upgrade of temporary copies, not a library update:
        changed pins or graphics remain changed and still fail comparison.
        """
        pending = {}
        for symbol in symbols:
            key = hashlib.sha256(sx.dumps(symbol).encode()).hexdigest()
            if key not in self.symbol_signatures:
                pending[key] = symbol
        if not pending:
            return
        library = sx.parse('(kicad_symbol_lib (version 20211014) (generator "oomp"))')
        keys = list(pending)
        for index, key in enumerate(keys):
            library.append(rename_symbol(pending[key], f'OompCompare{index}'))
        with tempfile.TemporaryDirectory(prefix='oomp_kicad_compare_') as temporary:
            source = Path(temporary) / 'input.kicad_sym'
            output = Path(temporary) / 'upgraded.kicad_sym'
            source.write_text(sx.document(library), encoding='utf-8')
            result = subprocess.run([str(self.root / 'bin/kicad-cli.exe'), 'sym', 'upgrade', '--force',
                                     '--output', str(output), str(source)], capture_output=True, text=True, timeout=120)
            if result.returncode or not output.is_file():
                raise RuntimeError('KiCad symbol comparison format upgrade failed: ' + result.stderr)
            upgraded = sx.parse(output.read_text(encoding='utf-8'))
        for node in sx.children(upgraded, 'symbol'):
            index = int(str(node[1]).replace('OompCompare', ''))
            self.symbol_signatures[keys[index]] = symbol_signature(node)

    def symbol_signature(self, symbol):
        self.prepare_symbol_signatures([symbol])
        return self.symbol_signatures[hashlib.sha256(sx.dumps(symbol).encode()).hexdigest()]

    def footprint_path(self, library_id):
        if not isinstance(library_id, str) or ':' not in library_id:
            return None
        library, entry = library_id.split(':', 1)
        if any(char in library + entry for char in ['/','\\']) or '..' in library + entry:
            return None
        path = self.library_root / 'footprints' / f'{library}.pretty' / f'{entry}.kicad_mod'
        return path if path.is_file() else None

    def symbol(self, library_id, trail=None):
        if not isinstance(library_id, str) or ':' not in library_id:
            raise KeyError(library_id)
        library, entry = library_id.split(':', 1)
        if any(char in library + entry for char in ['/','\\']) or '..' in library + entry:
            raise KeyError(library_id)
        if library not in self.symbols:
            path = self.library_root / 'symbols' / f'{library}.kicad_sym'
            if not path.is_file():
                raise KeyError(library_id)
            parsed = sx.parse(path.read_text(encoding='utf-8'))
            self.symbols[library] = {str(item[1]): item for item in sx.children(parsed, 'symbol')}
        if entry not in self.symbols[library]:
            raise KeyError(library_id)
        node = copy.deepcopy(self.symbols[library][entry])
        parent_name = sx.value(node, 'extends')
        if not parent_name:
            return node
        trail = list(trail or [])
        if library_id in trail:
            raise ValueError(f'Circular symbol inheritance: {library_id}')
        parent = self.symbol(f'{library}:{parent_name}', trail + [library_id])
        parent = rename_symbol(parent, entry)
        for item in node[2:]:
            name = sx.tag(item)
            if name == 'extends':
                continue
            if name in ['property', 'symbol']:
                identity = str(item[1])
                parent = [old for old in parent if not (sx.tag(old) == name and str(old[1]) == identity)]
            else:
                parent = [old for old in parent if sx.tag(old) != name]
            parent.append(copy.deepcopy(item))
        return parent

    def hand_solder(self, machine_id):
        path = self.footprint_path(machine_id)
        if path is None:
            return ''
        if 'HandSolder' in path.stem:
            return machine_id
        matches = sorted(path.parent.glob(path.stem + '_*HandSolder*.kicad_mod'))
        if len(matches) == 1:
            return machine_id.split(':')[0] + ':' + matches[0].stem
        return ''


def project_candidates(parts_directory):
    """Read local historical evidence; never scan the project repository.

    The retained function name keeps callers compatible. Selection still checks
    installed masters and preserves ambiguous/disabled fallback behaviour.
    """
    evidence = ROOT / 'source_file/kicad_library/project_fallback_candidates.json'
    if not evidence.is_file():
        raise FileNotFoundError('Missing component library candidate evidence: ' + str(evidence))
    return json.loads(evidence.read_text(encoding='utf-8'))['candidates']


def select_sources(part, masters, candidates):
    add_kicad_details(part)
    selections = copy.deepcopy(part['kicad'])
    # YAML null is an explicit empty selection and overrides family defaults.
    for field in ('symbol', 'machine_solder', 'hand_solder'):
        if selections.get(field) is None:
            selections[field] = ''
    issues = []
    if part.get('kicad_review_blocked'):
        return {'symbol': '', 'machine_solder': '', 'hand_solder': '', 'allow_project_fallback': False}, [str(part['kicad_review_blocked'])]
    for field, candidate_key in [['symbol', 'symbols'], ['machine_solder', 'footprints']]:
        if selections.get(field):
            continue
        if selections.get('allow_project_fallback', True) is False:
            issues.append(f'{field}: project footprint/symbol fallback disabled by populate; exact master verification is pending.')
            continue
        available = []
        for candidate in candidates.get(candidate_key, []):
            try:
                exists = masters.symbol(candidate) if field == 'symbol' else masters.footprint_path(candidate)
            except KeyError:
                exists = None
            if exists is not None and candidate not in available:
                available.append(candidate)
        if len(available) == 1:
            selections[field] = available[0]
        elif len(available) > 1:
            issues.append(f'Conflicting {field} masters: {", ".join(available)}. Define kicad.{field} in populate-extra.')
    machine = selections.get('machine_solder', '')
    if machine and 'HandSolder' in machine:
        selections['hand_solder'] = selections.get('hand_solder') or machine
        selections['machine_solder'] = ''
        issues.append('Only a hand-solder source is known; no machine-solder geometry guessed.')
    if selections.get('machine_solder') and not selections.get('hand_solder') and not part.get('zcode_part_source'):
        selections['hand_solder'] = masters.hand_solder(selections.get('machine_solder', ''))
    return selections, issues


def footprint_with_identity(source, part_id, mark, display_name):
    root = copy.deepcopy(source)
    root[1] = sx.q(part_id)
    for item in sx.children(root, 'property'):
        if item[1] == 'Value':
            item[2] = sx.q(part_id)
    # A conservative beside-the-body label. Include pad extents and all
    # drawing vertices so the code clears copper and the existing outline.
    min_y = 0.0
    def visit(node):
        nonlocal min_y
        for item in node:
            if not isinstance(item, list):
                continue
            if sx.tag(item) in ['start', 'end', 'center', 'xy'] and len(item) >= 3:
                min_y = min(min_y, float(item[2]))
            if sx.tag(item) == 'pad':
                position = sx.child(item, 'at')
                size = sx.child(item, 'size')
                if position and size:
                    # max size is conservative even for rotated pads.
                    min_y = min(min_y, float(position[2]) - max(float(size[1]), float(size[2])) / 2)
            if sx.tag(item) in ['property', 'fp_text'] and sx.value(item, 'layer') == 'F.SilkS':
                position = sx.child(item, 'at')
                effects = sx.child(item, 'effects')
                font = sx.child(effects, 'font') if effects else None
                size = sx.child(font, 'size') if font else None
                if position and size and sx.value(item, 'hide') != 'yes' and 'hide' not in item:
                    min_y = min(min_y, float(position[2]) - float(size[2]) / 2)
            if sx.tag(item) != 'model':
                visit(item)
    visit(root)
    mark_y = round(min_y - 1.5, 4)
    root.append(sx.parse(
        f'(fp_text user "{mark}" (at 0 {mark_y}) (layer "F.SilkS") '
        '(effects (font (size 0.8 0.8) (thickness 0.12))))'
    ))
    return root, mark_y


def library_current(part, directory, masters=None, candidates=None):
    """Check selections, resolved masters and every promised generated asset."""
    output = Path(directory) / 'data/kicad'
    try:
        manifest = json.loads((output / 'manifest.json').read_text(encoding='utf-8'))
        if yaml.safe_load((output / 'manifest.yaml').read_text(encoding='utf-8')) != manifest:
            return False
        if manifest.get('oomp_id') != Path(directory).name:
            return False
        selection = part.get('kicad') or {}
        if not isinstance(selection, dict):
            return False
        if selection.get('applicability') == 'not_applicable':
            family = (part.get('taxonomy_5') in ('crimp', 'housing') or
                      (part.get('taxonomy_5') == 'panel_mount' and part.get('component_role') == 'panel_mount_socket') or
                      part.get('taxonomy_3') == 'header_oobb')
            return (part.get('taxonomy_2') == 'connector' and family and
                    isinstance(selection.get('reason'), str) and bool(selection['reason'].strip()) and
                    not any(selection.get(k) for k in ('symbol', 'machine_solder', 'hand_solder')) and
                    manifest.get('status') == 'not_applicable' and not manifest.get('assets')
                    and manifest.get('reason') == selection.get('reason')
                    and part.get('pcb_mountable') is False
                    and not any(output.rglob('*.kicad_sym')) and not any(output.rglob('*.kicad_mod')))
        if manifest.get('status') != 'complete':
            return False
        masters = masters or Masters()
        candidates = candidates if candidates is not None else project_candidates(Path(directory).parent)
        selections, _ = select_sources(copy.deepcopy(part), masters, candidates.get(Path(directory).name, {}))
        check_kf235_selection(Path(directory).name, part, selections)
        check_kento_selection(Path(directory).name, part, selections)
        assets = {a['kind']: a for a in manifest['assets']}
        expected = ['symbol', 'machine_solder'] + (['hand_solder'] if selections.get('hand_solder') else [])
        if set(assets) != set(expected):
            return False
        for kind, asset in assets.items():
            if asset.get('source') != selections.get(kind, '') or asset.get('pin_remap') != part.get('kicad_pin_remap'):
                return False
            path = (output / asset['file']).resolve()
            if not path.is_relative_to(output.resolve()) or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != asset.get('sha256'):
                return False
            if kind == 'symbol':
                if asset.get('symbol_metadata', {}) != (part.get('kicad_symbol_metadata') or {}):
                    return False
                if asset.get('pin_electrical_types', {}) != (part.get('kicad_pin_electrical_types') or {}):
                    return False
                if asset.get('symbol_variant') != part.get('kicad_symbol_variant'):
                    return False
                source = hashlib.sha256(sx.dumps(masters.symbol(asset['source'])).encode()).hexdigest()
            else:
                source_path = masters.footprint_path(asset['source'])
                if source_path is None:
                    return False
                source = hashlib.sha256(source_path.read_bytes()).hexdigest()
                if ((kind == 'machine_solder' or part.get('kicad_land_pattern') in DUAL_VARIANT_PATTERNS)
                        and asset.get('land_pattern') != part.get('kicad_land_pattern')):
                    return False
            if source != asset.get('source_sha256'):
                return False
        return True
    except (OSError, ValueError, KeyError, TypeError):
        return False


def build_part(part_directory, masters=None, candidates=None):
    directory = Path(part_directory).resolve()
    part_id = directory.name
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf-8'))
    if part.get('taxonomy_1') not in ['electronic', 'mechanical']:
        return None
    if part.get('kicad', {}).get('applicability') == 'not_applicable':
        selection = part['kicad']
        cable_item = part.get('taxonomy_5') in ('crimp', 'housing')
        panel_socket = (part.get('taxonomy_5') == 'panel_mount'
                        and part.get('component_role') == 'panel_mount_socket')
        prepared_header = part.get('taxonomy_3') == 'header_oobb'
        reason = selection.get('reason')
        if (part.get('taxonomy_2') != 'connector' or not (cable_item or panel_socket or prepared_header)
                or part.get('pcb_mountable') is not False or not isinstance(reason, str) or not reason.strip()):
            raise ValueError('KiCad not_applicable requires an explicitly non-PCB cable item or panel socket and a reason.')
        if any(selection.get(key) for key in ('symbol', 'machine_solder', 'hand_solder')):
            raise ValueError('A non-PCB connector cannot also select PCB library assets.')
        output = directory / 'data/kicad'
        previous = output / 'manifest.json'
        if previous.is_file() and json.loads(previous.read_text(encoding='utf-8')).get('assets'):
            raise ValueError('Existing KiCad assets require review before changing applicability.')
        if output.exists() and (any(output.rglob('*.kicad_sym')) or any(output.rglob('*.kicad_mod'))):
            raise ValueError('Existing KiCad assets require review before changing applicability.')
        manifest = {'format_version': 1, 'oomp_id': part_id, 'status': 'not_applicable',
                    'assets': [], 'issues': [], 'reason': selection['reason']}
        write_report(output / 'manifest', manifest)
        write_changed(output / 'README.md', '# KiCad applicability\n\n' + selection['reason']
                      + '\n\nThis item has no PCB solder pads. See the [component record](../../README.md) '
                      'for compatible cable components.\n')
        return manifest
    masters = masters or Masters()
    if candidates is None:
        candidates = project_candidates(directory.parent)
    selections, issues = select_sources(part, masters, candidates.get(part_id, {}))
    check_kf235_selection(part_id, part, selections)
    check_kento_selection(part_id, part, selections)
    output = directory / 'data/kicad'
    old_manifest_path = output / 'manifest.json'
    old_manifest = json.loads(old_manifest_path.read_text()) if old_manifest_path.is_file() else {'assets': []}
    assets = []
    mark = str(part.get('md5_6_alpha_upper', part.get('md5_6_alpha', ''))).upper()
    if not re.fullmatch(r'[A-Z0-9]{1,6}', mark):
        raise ValueError(f'{part_id}: missing existing MD5 alpha identifier')
    symbol_id = selections.get('symbol', '')
    remap = part.get('kicad_pin_remap')
    remapped_symbol = None
    remapped_footprints = {}
    if remap:
        remapped_symbol = copy.deepcopy(masters.symbol(symbol_id))
        for variant in ('machine_solder', 'hand_solder'):
            source_id = selections.get(variant, '')
            if not source_id:
                continue
            source_path = masters.footprint_path(source_id)
            if source_path is None:
                raise ValueError(f'Cannot apply pin remap: {variant} master is unavailable')
            remapped_footprints[variant] = sx.parse(source_path.read_text(encoding='utf-8'))
        if not remapped_footprints:
            raise ValueError('Cannot apply pin remap without a verified footprint')
        remap_pin_numbers(remapped_symbol, list(remapped_footprints.values()), remap)
    try:
        symbol = masters.symbol(symbol_id)
        renamed = rename_symbol(remapped_symbol if remap else symbol, part_id)
        symbol_variant = part.get('kicad_symbol_variant')
        if symbol_variant:
            if symbol_variant != 'nexperia_74hc4066bq_optional_exposed_land' or symbol_id != 'Analog_Switch:CD4066BE':
                raise ValueError('Unsupported KiCad symbol variant or master')
            footprint_path = masters.footprint_path(selections.get('machine_solder', ''))
            if footprint_path is None or selections['machine_solder'] != 'Package_DFN_QFN:DHVQFN-14-1EP_2.5x3mm_P0.5mm_EP1x1.5mm':
                raise ValueError('74HC4066 exposed-land symbol requires the reviewed footprint')
            footprint = sx.parse(footprint_path.read_text(encoding='utf-8'))
            if {str(p[1]) for p in sx.children(footprint, 'pad') if str(p[1])} != {str(i) for i in range(1, 16)}:
                raise ValueError('74HC4066 exposed-land footprint must have pads 1 through 15')
            add_nexperia_4066_exposed_land(renamed)
        pin_types = part.get('kicad_pin_electrical_types') or {}
        valid_pin_types = {'input', 'output', 'bidirectional', 'tri_state', 'passive',
                           'free', 'unspecified', 'power_in', 'power_out', 'open_collector',
                           'open_emitter', 'no_connect'}
        if (not isinstance(pin_types, dict) or any(not isinstance(number, str) or not number
                or not isinstance(pin_type, str) or pin_type not in valid_pin_types
                for number, pin_type in pin_types.items())):
            raise ValueError('Invalid KiCad pin electrical type overrides')
        matched = {number: 0 for number in pin_types}
        for unit in sx.children(renamed, 'symbol'):
            for pin in sx.children(unit, 'pin'):
                number = str(sx.child(pin, 'number')[1])
                if number in pin_types:
                    pin[1] = pin_types[number]
                    matched[number] += 1
        if any(count != 1 for count in matched.values()):
            raise ValueError('Each KiCad electrical type override must match exactly one symbol pin')
        symbol_metadata = part.get('kicad_symbol_metadata') or {}
        if (not isinstance(symbol_metadata, dict)
                or set(symbol_metadata) - {'Datasheet', 'Description'}
                or any(not isinstance(value, str) or not value.strip() for value in symbol_metadata.values())):
            raise ValueError('KiCad symbol metadata must contain nonempty Datasheet or Description strings')
        for prop in sx.children(renamed, 'property'):
            if str(prop[1]) in symbol_metadata:
                prop[2] = sx.q(symbol_metadata[str(prop[1])])
            if prop[1] == 'Value':
                prop[2] = sx.q(part.get('name_readable', part_id))
            if prop[1] == 'Footprint':
                if masters.footprint_path(selections.get('machine_solder', '')):
                    prop[2] = sx.q(f'OOMP_MachineSolder:{part_id}')
                elif masters.footprint_path(selections.get('hand_solder', '')):
                    prop[2] = sx.q(f'OOMP_HandSolder:{part_id}')
                else:
                    prop[2] = sx.q('')
            if prop[1] == 'ki_fp_filters':
                prop[2] = sx.q(f'OOMP*:{part_id}')
        symbol_root = sx.parse('(kicad_symbol_lib (version 20241209) (generator "oomp"))')
        symbol_root.append(renamed)
        filename = f'{part_id}.kicad_sym'
        write_changed(output / filename, sx.document(symbol_root))
        assets.append({'kind': 'symbol', 'source': symbol_id, 'file': filename,
                       'source_sha256': hashlib.sha256(sx.dumps(symbol).encode()).hexdigest()})
        if symbol_metadata:
            assets[-1]['symbol_metadata'] = symbol_metadata.copy()
        if pin_types:
            assets[-1]['pin_electrical_types'] = pin_types.copy()
        if symbol_variant:
            assets[-1]['symbol_variant'] = symbol_variant
        if remap:
            assets[-1]['pin_remap'] = remap
    except KeyError:
        issues.append(f'Official symbol master unavailable: {symbol_id or "not selected"}')
    for variant in ['machine_solder', 'hand_solder']:
        (output / variant).mkdir(parents=True, exist_ok=True)
        source_id = selections.get(variant, '')
        source_path = masters.footprint_path(source_id)
        if source_path is None:
            issues.append(f'Official {variant} footprint unavailable: {source_id or "not selected"}')
            write_changed(output / variant / 'README.md', f'# {variant.replace("_", " ").title()}\n\nNo verified official master is available. See [../manifest.yaml](../manifest.yaml). No pad geometry has been guessed.\n')
            continue
        source = remapped_footprints[variant] if remap else sx.parse(source_path.read_text(encoding='utf-8'))
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'kemet_c1006_x5r_1210_ge_22uf':
            source = kemet_1210_high_capacitance_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') in ('kemet_c1006_x5r_0603_density_b', 'kemet_c1003_c0g_0603_density_b'):
            source = kemet_0603_x5r_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') in ('diodes_ds36196_sot23', 'diodes_ds35415_sot23', 'diodes_ds31735_sot23'):
            source = diodes_sot23_ds36196_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'worldsemi_ws2812b_mini_v6':
            source = worldsemi_ws2812b_mini_v6_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'opsco_sk6805_ec15':
            source = opsco_ec15_land_pattern(source)
        if part.get('kicad_land_pattern') == 'te_1776275_2':
            if (source_id != 'TerminalBlock_4Ucon:TerminalBlock_4Ucon_1x02_P3.50mm_Horizontal'
                    or part.get('part_number_manufacturer') != '1776275-2'):
                raise ValueError('Unexpected master or part for TE 1776275-2')
            source = te_1776275_2_land_pattern(source)
        if part.get('kicad_land_pattern') == KF235_PATTERN:
            source = kf235_land_pattern(source)
        if part.get('kicad_land_pattern') == KENTO_PATTERN:
            source = kento_land_pattern(source, remapped_symbol)
        footprint, mark_y = footprint_with_identity(source, part_id, mark, part.get('name_readable', part_id))
        filename = f'{variant}/{part_id}.kicad_mod'
        write_changed(output / filename, sx.document(footprint))
        # A replacement may keep the same filename but have no package model.
        if not sx.children(footprint, 'model'):
            retire_obsolete(output, [f'kicad_footprint_{variant}{ext}' for ext in ('.step', '_3d.png')], [])
        provenance = f'Source: `{source_id}`.'
        if part.get('kicad_land_pattern') == KF235_PATTERN:
            provenance = f'KEFA KF235-5.0 Rev A p. 1, P=2. KiCad fields only from `{source_id}`.'
        elif part.get('kicad_land_pattern') == KENTO_PATTERN:
            provenance = (f'[KENTO KT-3528](../../datasheet.pdf), printed pp. 2 and 7. Anode 1, marked cathode 2. '
                          f'Both variants use 1.4 × 2.6 mm pads with a 1.5 mm gap. KiCad fields only from `{source_id}`.')
        write_changed(output / variant / 'README.md', f'# {variant.replace("_", " ").title()}\n\n[{part_id}]({part_id}.kicad_mod)\n\n{provenance} [License](../LICENSE.md).\n')
        assets.append({'kind': variant, 'source': source_id, 'file': filename,
                       'source_sha256': hashlib.sha256(source_path.read_bytes()).hexdigest(),
                       'mark': mark, 'mark_y_mm': mark_y})
        if remap:
            assets[-1]['pin_remap'] = remap
        if part.get('kicad_land_pattern') and (variant == 'machine_solder' or part['kicad_land_pattern'] in DUAL_VARIANT_PATTERNS):
            assets[-1]['land_pattern'] = part['kicad_land_pattern']
            assets[-1]['land_pattern_evidence'] = {
                'kemet_c1006_x5r_1210_ge_22uf': 'KEMET C1006_X5R p. 9, 1210 >=22 uF',
                'kemet_c1006_x5r_0603_density_b': 'KEMET C1006_X5R p. 9, 0603 density B',
                'kemet_c1003_c0g_0603_density_b': 'KEMET C1003_C0G p. 12, 0603 density B',
                'diodes_ds36196_sot23': 'Diodes DS36196 Rev 8-2 p. 5, suggested SOT-23 layout',
                'diodes_ds35415_sot23': 'Diodes DS35415 Rev 6-3 p. 6, suggested SOT-23 layout',
                'diodes_ds31735_sot23': 'Diodes DS31735 Rev 14-3 p. 6, suggested SOT-23 layout',
                'worldsemi_ws2812b_mini_v6': 'Worldsemi WS2812B-Mini-V6 V1.3 p. 2, recommended pad size and centres',
                'opsco_sk6805_ec15': 'OPSCO SK6805-EC15-001 A/1 pp. 4-5, top view and recommended PCB pads',
                'te_1776275_2': 'Tyco BUCHANAN catalogue 1308389 p. 96, side entry and 0.90 mm round leads',
                KF235_PATTERN: 'KEFA KF235-5.0 Rev A p. 1, P=2. Soldered board numbering and 2 mm copper pads.',
                KENTO_PATTERN: 'KENTO KT-3528 printed pp. 2 and 7 (PDF pp. 2 and 6), 1.4 x 2.6 mm pads, 1.5 mm gap.',
            }.get(part['kicad_land_pattern'], 'Unknown land pattern; review required')
    # A part may legitimately declare no hand-solder master (e.g. the array
    # footprints ship machine-only); two assets then already mean complete.
    expected_assets = 3 if selections.get('hand_solder') else 2
    manifest = {'format_version': 1, 'oomp_id': part_id, 'master_installation': str(masters.root),
                'status': 'complete' if len(assets) == expected_assets else 'needs_review',
                'assets': assets, 'issues': issues,
                'license': 'Derived from KiCad official libraries; see https://www.kicad.org/libraries/license/'}
    for asset in assets:
        asset['sha256'] = hashlib.sha256((output / asset['file']).read_bytes()).hexdigest()
    retire_obsolete(output, [item['file'] for item in old_manifest['assets']], [item['file'] for item in assets])
    write_report(output / 'manifest', manifest)
    write_changed(output / 'LICENSE.md', (ROOT / 'source_file/kicad_library/LICENSE.md').read_bytes())
    links = []
    for asset in assets:
        source = f"`{asset['source']}`"
        if asset.get('land_pattern') == KENTO_PATTERN:
            source = '[KENTO 3528R](../datasheet.pdf), printed pp. 2 and 7 (KiCad fields only from ' + source + ')'
        links.append(f"- [{asset['kind'].replace('_', ' ').title()}]({asset['file']}) — {source}")
    review = '\n'.join('- ' + issue for issue in issues) or 'All three assets are available.'
    write_changed(output / 'README.md', f'# KiCad assets: {part_id}\n\n' + '\n'.join(links)
                  + f'\n\n## Review\n\n{review}\n\nSilkscreen code: `{mark}`. Source provenance: [manifest](manifest.yaml).\n'
                  + '\nDerived from the [official KiCad libraries](https://www.kicad.org/libraries/license/).\n')
    return manifest


def package_libraries(parts_directory, output_directory, part_ids=None):
    parts_directory = Path(parts_directory)
    output = Path(output_directory)
    old_manifest_path = output / 'manifest.json'
    old_manifest = json.loads(old_manifest_path.read_text()) if old_manifest_path.is_file() else {'entries': []}
    entries = []
    symbols = sx.parse('(kicad_symbol_lib (version 20241209) (generator "oomp"))')
    review = []
    for manifest_path in sorted(parts_directory.glob('*/data/kicad/manifest.json')):
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        part_id = manifest['oomp_id']
        if part_ids is not None and part_id not in part_ids:
            continue
        review.append({'oomp_id': part_id, 'status': manifest['status'], 'issues': manifest['issues']})
        for asset in manifest['assets']:
            source = manifest_path.parent / asset['file']
            if asset['kind'] == 'symbol':
                symbols.extend(sx.children(sx.parse(source.read_text(encoding='utf-8')), 'symbol'))
                entries.append({'oomp_id': part_id, 'kind': 'symbol', 'file': 'OOMP.kicad_sym'})
            else:
                library = 'OOMP_MachineSolder' if asset['kind'] == 'machine_solder' else 'OOMP_HandSolder'
                destination = f'{library}.pretty/{part_id}.kicad_mod'
                write_changed(output / destination, source.read_bytes())
                entries.append({'oomp_id': part_id, 'kind': asset['kind'], 'file': destination})
    write_changed(output / 'OOMP.kicad_sym', sx.document(symbols))
    for name in ['OOMP_MachineSolder', 'OOMP_HandSolder']:
        (output / f'{name}.pretty').mkdir(parents=True, exist_ok=True)
    write_changed(output / 'sym-lib-table', '(sym_lib_table (version 7)\n (lib (name "OOMP")(type "KiCad")(uri "${KIPRJMOD}/OOMP.kicad_sym")(options "")(descr "OOMP symbols"))\n)\n')
    table = '(fp_lib_table (version 7)\n'
    for name in ['OOMP_MachineSolder', 'OOMP_HandSolder']:
        table += f' (lib (name "{name}")(type "KiCad")(uri "${{KIPRJMOD}}/{name}.pretty")(options "")(descr "OOMP footprints"))\n'
    write_changed(output / 'fp-lib-table', table + ')\n')
    retire_obsolete(output, [item['file'] for item in old_manifest['entries']], [item['file'] for item in entries] + ['OOMP.kicad_sym'])
    write_report(output / 'manifest', {'entries': entries, 'parts': review})
    write_changed(output / 'LICENSE.md', (ROOT / 'source_file/kicad_library/LICENSE.md').read_bytes())
    review_lines = ['# KiCad assets needing review', '',
                    'These entries are incomplete. No missing footprint geometry or symbol pinout was guessed.', '',
                    '| OOMP part | Missing assets / reason |', '| --- | --- |']
    for row in review:
        if row['status'] not in ('complete', 'not_applicable'):
            part_id = row['oomp_id']
            link = f'https://github.com/oomlout/oomp_electronic_version_5/tree/main/parts/{part_id}'
            reason = '; '.join(row['issues']).replace('|', '\\|')
            review_lines.append(f'| [{part_id}]({link}) | {reason} |')
    write_changed(output / 'NEEDS_REVIEW.md', '\n'.join(review_lines) + '\n')
    write_changed(output / 'README.md', '# OOMP KiCad libraries\n\n'
                  'In KiCad **Preferences → Manage Symbol Libraries**, add `OOMP.kicad_sym` as **OOMP**. '
                  'In **Manage Footprint Libraries**, add `OOMP_MachineSolder.pretty` and '
                  '`OOMP_HandSolder.pretty` using those exact nicknames.\n\n'
                  'For a portable project, place these files beside its `.kicad_pro` and use the included '
                  '`sym-lib-table` / `fp-lib-table`. Merge entries if tables already exist; do not overwrite them.\n\n'
                  'Missing assets are listed in [NEEDS_REVIEW.md](NEEDS_REVIEW.md) and [manifest.yaml](manifest.yaml); pads are never guessed. '
                  'Individual part sources live in `parts/<oomp_id>/data/kicad/`.\n\n'
                  'These derivatives retain the official KiCad library licensing, including its design exception. '
                  'See the [KiCad library license](https://www.kicad.org/libraries/license/). '
                  'Master source identifiers and checksums are recorded per part.\n')
    return {'parts': len(review), 'assets': len(entries),
            'needs_review': sum(row['status'] not in ('complete', 'not_applicable') for row in review)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--part', type=Path)
    parser.add_argument('--parts', type=Path, default=ROOT / 'parts')
    parser.add_argument('--output', type=Path, default=ROOT / 'kicad_libraries')
    parser.add_argument('--package-only', action='store_true')
    parser.add_argument('--kwargs', help='Roboclick action JSON')
    args = parser.parse_args()
    try:
        if args.kwargs:
            details = json.loads(args.kwargs)
            args.part = Path(details['directory'])
        if args.part:
            result = build_part(args.part)
            print(json.dumps(result, indent=2))
            return
        if not args.package_only:
            masters = Masters()
            candidates = project_candidates(args.parts)
            for directory in sorted(args.parts.iterdir()):
                if (directory / 'working.yaml').is_file():
                    result = build_part(directory, masters, candidates)
                    if result:
                        print(f"{directory.name}: {result['status']}", flush=True)
        print(package_libraries(args.parts, args.output))
    except Exception as error:
        log_run_error("kicad_library_agent", error)
        print(error)
        raise


if __name__ == '__main__':
    main()
