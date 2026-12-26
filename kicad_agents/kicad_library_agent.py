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
from kicad_agents import cad_custom, reviewed_tht
from kicad_agents.run_error_report import log_run_error
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_reviewed import AP7361C_33, CH340E, PROMOTED_SYMBOL_HASHES
from working_oomp_populate_kicad_decisions import (
    HOLE_LIBRARY, KINDS, SCHEMATIC_ONLY, SYMBOL_RECIPES, decision_for, decisions, partial_matches,
)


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


# Use the official circuit graphics while avoiding an unverified package pinout.
# The two filter channels are the upper and lower paths of Filter_EMI_LL.
LOGICAL_TERMINALS = {
    'electronic_connector_dc_power_jack_through_hole_right_angle_boomele_boom_precision_elec_dc003_with_head_1_0':
        (('', '', ''), ('P', 'S', 'SW')),
    'electronic_battery_coin_cell_6_8_mm_maxell_ml414h': (('+', '-'), ('+', '-')),
    'electronic_crystal_2016_surface_mount_4_pin_26_mhz_20_pf_txc_nx3225gd': (('1', '2'), ('X1', 'X2')),
    'electronic_led_1206_bottom_green': (('K', 'A'), ('K', 'A')),
    'electronic_transistor_sot_23_bipolar_pnp': (('B', 'C', 'E'), ('B', 'C', 'E')),
    'electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode': (('G', 'D', 'S'), ('G', 'D', 'S')),
    'electronic_transformer_surface_mount_usb_coilcraft_rfcmf1220100m4t':
        (('1', '2', '3', '4'), ('A1', 'A2', 'B1', 'B2')),
}


def use_logical_terminals(symbol, key, row, selections):
    expected, labels = LOGICAL_TERMINALS[key]
    if (row.get('decision') != 'partial_approved' or selections['symbol'] != SCHEMATIC_ONLY[key][-1]
            or selections.get('machine_solder') or selections.get('hand_solder')):
        raise ValueError(f'{key}: logical terminals require a reviewed symbol without a footprint')
    pins = [p for unit in sx.children(symbol, 'symbol') for p in sx.children(unit, 'pin')]
    names = {sx.value(p, 'number'): sx.value(p, 'name') for p in pins}
    if len(pins) != len(labels) or names != dict(zip(map(str, range(1, len(labels)+1)), expected)):
        raise ValueError(f'{key}: unexpected master pin definitions')
    for pin in pins:
        label = labels[int(sx.value(pin, 'number')) - 1]
        for field in ('name', 'number'):
            sx.child(pin, field)[1] = sx.q(label)
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Description':
            prop[2] = sx.q(row['reason'])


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


def nexperia_hef4060_symbol(symbol):
    """Label the 4060 with HEF4060B Rev 10 Fig. 2 and Table 2 functions."""
    units = [unit for unit in sx.children(symbol, 'symbol') if sx.children(unit, 'pin')]
    if len(units) != 1:
        raise ValueError('HEF4060 requires one verified 4060 pin unit')
    pins = sx.children(units[0], 'pin')
    expected_names = ['Q12', 'Q13', 'Q14', 'Q6', 'Q5', 'Q7', 'Q4', 'VSS',
                      '~{Φ0}', 'Φ0', '~{Φ1}', 'CLR', 'Q9', 'Q8', 'Q10', 'VDD']
    expected_types = ['output'] * 7 + ['power_in'] + ['input'] * 4 + ['output'] * 3 + ['power_in']
    expected_shapes = ['line'] * 8 + ['inverted_clock', 'clock', 'inverted_clock'] + ['line'] * 5
    expected = {str(i): (n, expected_types[i-1], expected_shapes[i-1])
                for i, n in enumerate(expected_names, 1)}
    actual = {sx.value(p, 'number'): (sx.value(p, 'name'), p[1], p[2]) for p in pins}
    if len(pins) != 16 or actual != expected:
        raise ValueError('HEF4060 requires the reviewed 4060 master pinout and shapes')
    names = ['Q11', 'Q12', 'Q13', 'Q5', 'Q4', 'Q6', 'Q3', 'VSS',
             'CEXT', 'REXT', 'RS', 'MR', 'Q8', 'Q7', 'Q9', 'VDD']
    for p in pins:
        number = int(sx.value(p, 'number'))
        sx.child(p, 'name')[1] = sx.q(names[number-1])
        if number in (9, 10):
            # Manufacturer's oscillator diagram shows inverter outputs at these nodes.
            p[1] = sx.Atom('output')
            p[2] = sx.Atom('line')


def broadcom_hcpl_so8_symbol(symbol, device):
    """Keep the reviewed KiCad graphic and represent both unused package pins."""
    unit, = [u for u in sx.children(symbol, 'symbol') if sx.children(u, 'pin')]
    pins = sx.children(unit, 'pin')
    actual = {sx.value(p, 'number'): (sx.value(p, 'name'), str(p[1])) for p in pins}
    if device == '0501':
        expected = {str(n): ('NC', 'no_connect') if n in (1, 4) else ('', 'passive') for n in range(1, 9)}
        if actual != expected or len(pins) != 8:
            raise ValueError('HCPL-0501 requires the reviewed 6N135 master')
        for pin in pins:
            n = sx.value(pin, 'number')
            if n in ('5', '8'):
                pin[1] = sx.Atom('power_in')
            elif n == '6':
                pin[1] = sx.Atom('open_collector')
    elif device == '0600':
        expected = {'1': ('NC', 'no_connect'), '2': ('A', 'passive'), '3': ('C', 'passive'),
                    '5': ('GND', 'power_in'), '6': ('VO', 'open_collector'),
                    '7': ('EN', 'input'), '8': ('VCC', 'power_in')}
        if actual != expected or len(pins) != 7:
            raise ValueError('HCPL-0600 requires the reviewed HCPL-0600 master')
        nc = copy.deepcopy(next(p for p in pins if sx.value(p, 'number') == '1'))
        sx.child(nc, 'number')[1] = sx.q('4')
        sx.child(nc, 'at')[2] = sx.Atom('-7.62')
        unit.append(nc)
    else:
        raise ValueError('Unsupported Broadcom optocoupler')


def ti_sn74lvcc4245a_symbol(symbol):
    """Adapt the KiCad 245 transceiver to TI's dual-supply 24-pin pinout."""
    units = [unit for unit in sx.children(symbol, 'symbol') if sx.children(unit, 'pin')]
    if len(units) != 1:
        raise ValueError('SN74LVCC4245A requires one transceiver pin unit')
    unit = units[0]
    pins = sx.children(unit, 'pin')
    expected = {'1': ('A->B', 'input'), '10': ('GND', 'power_in'),
                '19': ('CE', 'input'), '20': ('VCC', 'power_in')}
    expected.update({str(n + 2): (f'A{n}', 'tri_state') for n in range(8)})
    expected.update({str(18 - n): (f'B{n}', 'tri_state') for n in range(8)})
    if len(pins) != 20 or {sx.value(p, 'number'): (sx.value(p, 'name'), p[1]) for p in pins} != expected:
        raise ValueError('SN74LVCC4245A requires the reviewed 245 master pinout')
    ground = next(p for p in pins if sx.value(p, 'number') == '10')
    supply = next(p for p in pins if sx.value(p, 'number') == '20')
    grounds = [copy.deepcopy(ground), copy.deepcopy(ground)]
    supply_b = copy.deepcopy(supply)
    for pin in pins:
        old, name = sx.value(pin, 'number'), sx.value(pin, 'name')
        if name.startswith(('A', 'B')) and len(name) == 2 and name[1].isdigit():
            channel = int(name[1]) + 1
            sx.child(pin, 'number')[1] = sx.q(str(channel + 2 if name[0] == 'A' else 22 - channel))
            sx.child(pin, 'name')[1] = sx.q(f'{name[0]}{channel}')
            pin[1] = sx.Atom('bidirectional')
        elif old == '1':
            sx.child(pin, 'number')[1], sx.child(pin, 'name')[1] = sx.q('2'), sx.q('DIR')
        elif old == '19':
            sx.child(pin, 'number')[1], sx.child(pin, 'name')[1] = sx.q('22'), sx.q('OE')
        elif old == '10':
            sx.child(pin, 'number')[1] = sx.q('11')
            sx.child(pin, 'at')[1] = sx.Atom('-2.54')
        elif old == '20':
            sx.child(pin, 'number')[1], sx.child(pin, 'name')[1] = sx.q('1'), sx.q('VCCA')
            sx.child(pin, 'at')[1] = sx.Atom('-2.54')
    for pin, number, x in zip(grounds, ('12', '13'), ('0', '2.54')):
        sx.child(pin, 'number')[1] = sx.q(number)
        sx.child(pin, 'at')[1] = sx.Atom(x)
        unit.append(pin)
    sx.child(supply_b, 'number')[1], sx.child(supply_b, 'name')[1] = sx.q('24'), sx.q('VCCB')
    sx.child(supply_b, 'at')[1] = sx.Atom('2.54')
    unit.append(supply_b)
    unit.append(sx.parse('(pin no_connect line (at 7.62 -12.7 180) (length 0) (hide yes) '
                         '(name "NC" (effects (font (size 1.27 1.27)))) '
                         '(number "23" (effects (font (size 1.27 1.27)))))'))


def nexperia_74lvc4245a_symbol(symbol):
    """Adapt the dual-supply graphic to Nexperia's different bus and supply pins."""
    ti_sn74lvcc4245a_symbol(symbol)
    unit, = [u for u in sx.children(symbol, 'symbol') if sx.children(u, 'pin')]
    pins = sx.children(unit, 'pin')
    for pin in pins:
        name = sx.value(pin, 'name')
        if name.startswith(('A', 'B')) and len(name) == 2 and name[1].isdigit():
            sx.child(pin, 'name')[1] = sx.q(f'{name[0]}{int(name[1])-1}')
    nc, = [p for p in pins if sx.value(p, 'number') == '23']
    supply_a, = [p for p in pins if sx.value(p, 'number') == '1']
    supply_b, = [p for p in pins if sx.value(p, 'number') == '24']
    supply_b2 = copy.deepcopy(supply_b)
    sx.child(supply_b2, 'number')[1] = sx.q('23')
    sx.child(supply_a, 'at')[1] = sx.Atom('-5.08')
    sx.child(supply_b, 'at')[1] = sx.Atom('0')
    sx.child(supply_b2, 'at')[1] = sx.Atom('5.08')
    unit.remove(nc)
    unit.append(supply_b2)


def ti_sn74cbtlv3245a_symbol(symbol):
    """Derive TI's single-enable eight-channel switch from the 3861 graphic."""
    units = [unit for unit in sx.children(symbol, 'symbol') if sx.children(unit, 'pin')]
    if len(units) != 1:
        raise ValueError('SN74CBTLV3245A requires one bus-switch pin unit')
    unit = units[0]
    pins = sx.children(unit, 'pin')
    expected = {'1': ('NC', 'no_connect'), '12': ('GND', 'power_in'),
                '23': ('~{OE}', 'input'), '24': ('VCC', 'power_in')}
    expected.update({str(n + 1): (f'A{n}', 'passive') for n in range(1, 11)})
    expected.update({str(23 - n): (f'B{n}', 'passive') for n in range(1, 11)})
    if len(pins) != 24 or {sx.value(p, 'number'): (sx.value(p, 'name'), p[1]) for p in pins} != expected:
        raise ValueError('SN74CBTLV3245A requires the reviewed 10-switch master pinout')
    for pin in pins:
        old, name = sx.value(pin, 'number'), sx.value(pin, 'name')
        if old in {'10', '11', '13', '14'}:
            unit.remove(pin)
        elif name.startswith('B') and name[1:].isdigit():
            sx.child(pin, 'number')[1] = sx.q(str(19 - int(name[1:])))
        elif old in {'12', '23', '24'}:
            sx.child(pin, 'number')[1] = sx.q({'12': '10', '23': '19', '24': '20'}[old])


def adi_ade7953_symbol(symbol):
    """Represent the programmable, dual-direction ADE7953 pins conservatively."""
    pins = [p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')]
    actual = {str(sx.value(p, 'number')): (str(sx.value(p, 'name')), str(p[1])) for p in pins}
    expected_names = ['ZX', '~{RESET}', 'VINTD', 'DGND', 'IAP', 'IAN', 'PULL_HIGH',
                      'PULL_HIGH', 'IBP', 'IBN', 'VN', 'VP', 'REF', 'PULL_LOW',
                      'VINTA', 'AGND', 'VDD', 'CLKIN', 'CLKOUT', '~{REVP}', 'ZX_I',
                      '~{IRQ}', 'CF1', 'CF2', 'SCLK', 'MISO/SDA/TX', 'MOSI/SCL/RX', '~{CS}', 'EP']
    if (len(pins) != 29 or set(actual) != {str(i) for i in range(1, 30)}
            or [actual[str(i)][0] for i in range(1, 30)] != expected_names
            or actual['13'][1] != 'input' or actual['22'][1] != 'open_collector'
            or actual['27'][1] != 'input'):
        raise ValueError('ADE7953 requires the reviewed 29-terminal master')
    for pin in pins:
        number = str(sx.value(pin, 'number'))
        if number == '13':
            pin[1] = sx.Atom('passive')  # Internal reference or external source.
        elif number == '20':
            sx.child(pin, 'name')[1] = sx.q('REVP')  # Alternate outputs are programmable.
        elif number == '22':
            pin[1] = sx.Atom('output')  # Datasheet specifies both source and sink drive.
        elif number == '27':
            pin[1] = sx.Atom('bidirectional')  # Electrical table also lists this as an output.


def tl431_so8_symbol(symbol):
    """Expose each physical anode pad while retaining the reviewed graphic."""
    units = [u for u in sx.children(symbol, 'symbol') if sx.children(u, 'pin')]
    if len(units) != 1:
        raise ValueError('TL431 SO-8 requires the reviewed TL431D master')
    unit = units[0]
    pins = sx.children(unit, 'pin')
    signature = {str(sx.value(p, 'number')): (str(sx.value(p, 'name')), str(p[1]),
                 tuple(str(v) for v in sx.child(p, 'at')[1:])) for p in pins}
    expected = {'1': ('K', 'passive', ('2.54', '0', '180')),
                '8': ('REF', 'passive', ('0', '2.54', '270')),
                '[2,3,6,7]': ('A', 'passive', ('-2.54', '0', '0'))}
    if len(pins) != 3 or signature != expected:
        raise ValueError('TL431 SO-8 requires the reviewed TL431D master')
    anode = next(p for p in pins if str(sx.value(p, 'number')) == '[2,3,6,7]')
    sx.child(anode, 'number')[1] = sx.q('2')
    for number in ('3', '6', '7'):
        pin = copy.deepcopy(anode)
        sx.child(pin, 'number')[1] = sx.q(number)
        unit.append(pin)


def ti_sn75451b_symbol(symbol):
    """Convert a guarded quad open-collector AND symbol to the two-gate driver."""
    units = sx.children(symbol, 'symbol')
    by_suffix = {str(u[1]).rsplit('_', 2)[-2] + '_' + str(u[1]).rsplit('_', 2)[-1]: u for u in units}
    if set(by_suffix) != {f'{n}_{style}' for n in range(1, 5) for style in (1, 2)} | {'5_0', '5_1'}:
        raise ValueError('SN75451B requires the reviewed 74LS09 units')
    expected = {'1_1': [('1', 'input'), ('2', 'input'), ('3', 'open_collector')],
                '2_1': [('4', 'input'), ('5', 'input'), ('6', 'open_collector')],
                '5_0': [('7', 'power_in'), ('14', 'power_in')]}
    for name, wanted in expected.items():
        actual = [(str(sx.value(p, 'number')), str(p[1])) for p in sx.children(by_suffix[name], 'pin')]
        if actual != wanted:
            raise ValueError('SN75451B requires the reviewed 74LS09 pins')
    keep = [by_suffix[x] for x in ('1_1', '2_1', '5_0', '5_1')]
    symbol[:] = [item for item in symbol if not (isinstance(item, list)
                 and (sx.tag(item) == 'body_styles' or (sx.tag(item) == 'symbol' and item not in keep)))]
    for pin in sx.children(by_suffix['2_1'], 'pin'):
        old = str(sx.value(pin, 'number'))
        sx.child(pin, 'number')[1] = sx.q({'4': '7', '5': '6', '6': '5'}[old])
    for pin in sx.children(by_suffix['5_0'], 'pin'):
        number = str(sx.value(pin, 'number'))
        sx.child(pin, 'number')[1] = sx.q({'7': '4', '14': '8'}[number])
    for suffix in ('5_0', '5_1'):
        unit = by_suffix[suffix]
        unit[1] = sx.q(str(unit[1]).rsplit('_', 2)[0] + '_3_' + suffix[-1])
    for name, y in (('Reference', '20.32'), ('Value', '17.78')):
        prop, = [p for p in sx.children(symbol, 'property') if p[1] == name]
        sx.child(prop, 'at')[1:3] = [sx.Atom('0'), sx.Atom(y)]


def ti_sn75453b_symbol(symbol):
    """Adapt the reviewed OR graphic to the dual open-collector driver."""
    units = sx.children(symbol, 'symbol')
    gates = [next((u for u in units if str(u[1]).endswith('_' + suffix)), None)
             for suffix in ('1_1', '2_1')]
    for gate, numbers in zip(gates, (('1', '2', '3'), ('4', '5', '6'))):
        if gate is None or len(sx.children(gate, 'arc')) != 3:
            raise ValueError('SN75453B requires the reviewed OR gate graphic')
        pins = sx.children(gate, 'pin')
        if [(str(sx.value(p, 'number')), str(p[1])) for p in pins] != [
                (numbers[0], 'input'), (numbers[1], 'input'), (numbers[2], 'output')]:
            raise ValueError('SN75453B requires the reviewed 74LS32 pins')
        pins[2][1] = sx.Atom('open_collector')
    ti_sn75451b_symbol(symbol)


def infineon_ir2117_symbol(symbol):
    """Remove IR2111's low-side output for the single-channel IR2117."""
    pins = [p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')]
    expected = {'1': ('VCC', 'power_in'), '2': ('IN', 'input'),
                '3': ('COM', 'power_in'), '4': ('LO', 'output'),
                '5': ('NC', 'no_connect'), '6': ('VS', 'passive'),
                '7': ('HO', 'output'), '8': ('VB', 'passive')}
    actual = {str(sx.value(p, 'number')): (str(sx.value(p, 'name')), str(p[1])) for p in pins}
    if len(pins) != 8 or actual != expected:
        raise ValueError('IR2117 requires the reviewed IR2111 symbol')
    pin = next(p for p in pins if str(sx.value(p, 'number')) == '4')
    pin[1] = sx.Atom('no_connect')
    sx.child(pin, 'name')[1] = sx.q('NC')
    pin.append([sx.Atom('hide'), sx.Atom('yes')])


def infineon_ir2520d_symbol(symbol):
    """Adapt the half-bridge graphic to the IR2520D ballast controller."""
    pins = [p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')]
    expected = {'1': ('VCC', 'power_in'), '2': ('RT', 'passive'),
                '3': ('CT', 'passive'), '4': ('COM', 'power_in'),
                '5': ('LO', 'output'), '6': ('VS', 'passive'),
                '7': ('HO', 'output'), '8': ('VB', 'passive')}
    actual = {str(sx.value(p, 'number')): (str(sx.value(p, 'name')), str(p[1])) for p in pins}
    if len(pins) != 8 or actual != expected:
        raise ValueError('IR2520D requires the reviewed IR2153 symbol')
    for pin in pins:
        old = str(sx.value(pin, 'number'))
        if old in {'2', '3', '4'}:
            sx.child(pin, 'number')[1] = sx.q({'2': '3', '3': '4', '4': '2'}[old])
        if old in {'2', '3'}:
            sx.child(pin, 'name')[1] = sx.q({'2': 'FMIN', '3': 'VCO'}[old])
    for name, y in (('Reference', '20.32'), ('Value', '17.78')):
        prop, = [p for p in sx.children(symbol, 'property') if p[1] == name]
        sx.child(prop, 'at')[1:3] = [sx.Atom('0'), sx.Atom(y)]


def atmel_at25df321a_symbol(symbol):
    """Adapt the reviewed serial-flash symbol to the dual-I/O AT25DF321A."""
    pins = [p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')]
    expected = {'1': ('~{CS}', 'input'), '2': ('SO/IO1', 'bidirectional'),
                '3': ('~{WP}/IO2', 'bidirectional'), '4': ('GND', 'power_in'),
                '5': ('SI/IO0', 'bidirectional'), '6': ('SCK', 'input'),
                '7': ('~{HOLD}/IO3', 'bidirectional'), '8': ('VCC', 'power_in')}
    actual = {str(sx.value(p, 'number')): (str(sx.value(p, 'name')), str(p[1])) for p in pins}
    if len(pins) != 8 or actual != expected:
        raise ValueError('AT25DF321A requires the reviewed AT25SF081 symbol')
    for pin in pins:
        number = str(sx.value(pin, 'number'))
        if number in {'3', '7'}:
            sx.child(pin, 'name')[1] = sx.q({'3': '~{WP}', '7': '~{HOLD}'}[number])
            pin[1] = sx.Atom('input')
        elif number in {'2', '5'}:
            sx.child(pin, 'name')[1] = sx.q({'2': 'SO/SOI', '5': 'SI/SIO'}[number])
    for name, y in (('Reference', '20.32'), ('Value', '17.78')):
        prop, = [p for p in sx.children(symbol, 'property') if p[1] == name]
        sx.child(prop, 'at')[1:3] = [sx.Atom('0'), sx.Atom(y)]


def exar_sp706_symbol(symbol):
    """Correct manual reset input on the reviewed equivalent supervisor graphic."""
    pins = [p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')]
    expected = {'1': ('~{MR}', 'passive'), '2': ('V_{CC}', 'power_in'),
                '3': ('GND', 'power_in'), '4': ('PFI', 'input'), '5': ('~{PFO}', 'output'),
                '6': ('WDI', 'input'), '7': ('~{RESET}', 'output'), '8': ('~{WDO}', 'output')}
    if len(pins) != 8 or {str(sx.value(p, 'number')): (str(sx.value(p, 'name')), str(p[1])) for p in pins} != expected:
        raise ValueError('SP706 requires the reviewed DIO705 master')
    pin, = [p for p in pins if str(sx.value(p, 'number')) == '1']
    pin[1] = sx.Atom('input')
    for name, y in (('Reference', '12.7'), ('Value', '10.16')):
        prop, = [p for p in sx.children(symbol, 'property') if p[1] == name]
        sx.child(prop, 'at')[1:3] = [sx.Atom('0'), sx.Atom(y)]


def microchip_tc7660_symbol(symbol):
    """Correct the flying-capacitor terminals of the reviewed 7660 graphic."""
    pins = [p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')]
    expected = {'1':('NC','no_connect'), '2':('CAP+','input'), '3':('GND','power_in'),
                '4':('CAP-','input'), '5':('VOUT','power_out'), '6':('LV','input'),
                '7':('OSC','input'), '8':('V+','power_in')}
    actual = {str(sx.value(p,'number')):(str(sx.value(p,'name')),str(p[1])) for p in pins}
    if len(pins) != 8 or actual != expected:
        raise ValueError('TC7660 requires the reviewed ICL7660 symbol')
    for pin in pins:
        if str(sx.value(pin,'number')) in {'2','4'}:
            pin[1] = sx.Atom('passive')
    # Long catalogue values collide with the reference when both share a row.
    for name, y in (('Reference', '15.24'), ('Value', '12.7')):
        prop, = [p for p in sx.children(symbol, 'property') if p[1] == name]
        sx.child(prop, 'at')[1:3] = [sx.Atom('0'), sx.Atom(y)]


def microchip_attiny_soic14_vdd(symbol):
    """Use the manufacturer supply label on the verified ATtiny pinout."""
    pins = [p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')]
    names = ['VCC','PA4','PA5','PA6','PA7','PB3','PB2','PB1','PB0',
             '~{RESET}/PA0','PA1','PA2','PA3','GND']
    expected = {str(i): (n, 'power_in' if i in (1,14) else 'bidirectional')
                for i, n in enumerate(names, 1)}
    actual = {str(sx.value(p, 'number')): (str(sx.value(p, 'name')), str(p[1])) for p in pins}
    if len(pins) != 14 or actual != expected:
        raise ValueError('ATtiny SOIC14 requires the reviewed device symbol')
    pin1, = [p for p in pins if str(sx.value(p, 'number')) == '1']
    sx.child(pin1, 'name')[1] = sx.q('VDD')


def ti_ads1219_pw_symbol(symbol):
    """Derive the ADS1219 PW pinout from the reviewed ADS1220 PW graphic."""
    pins = [p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')]
    old = [('SCLK','input'), ('~{CS}','input'), ('CLK','input'), ('DGND','power_in'),
           ('AVSS','power_in'), ('AIN3/REFN1','input'), ('AIN2','input'), ('REFN0','input'),
           ('REFP0','input'), ('AIN1','input'), ('AIN0/REFP1','input'), ('AVDD','power_in'),
           ('DVDD','power_in'), ('~{DRDY}','output'), ('DOUT/~{DRDY}','output'), ('DIN','input')]
    actual = {str(sx.value(p, 'number')): (str(sx.value(p, 'name')), str(p[1])) for p in pins}
    if len(pins) != 16 or actual != {str(i): v for i, v in enumerate(old, 1)}:
        raise ValueError('ADS1219 requires the reviewed ADS1220 PW symbol master')
    keywords = [p for p in sx.children(symbol, 'property') if str(p[1]) == 'ki_keywords']
    if len(keywords) != 1 or str(keywords[0][2]) != 'adc spi':
        raise ValueError('ADS1219 requires the reviewed ADS1220 keyword metadata')
    keywords[0][2] = sx.q('adc i2c')
    names = ['A0','A1','~{RESET}','DGND','AGND','AIN3','AIN2','REFN',
             'REFP','AIN1','AIN0','AVDD','DVDD','~{DRDY}','SDA','SCL']
    for pin in pins:
        n = int(sx.value(pin, 'number'))
        sx.child(pin, 'name')[1] = sx.q(names[n - 1])
        if n == 14:
            pin[1] = sx.Atom('open_collector')
        elif n == 15:
            pin[1] = sx.Atom('bidirectional')


def ti_sn74lvch16245a_symbol(symbol):
    """Keep the verified bus-transceiver graphic but use TI's bank pin names."""
    pins = [p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')]
    bnums = [2, 3, 5, 6, 8, 9, 11, 12, 13, 14, 16, 17, 19, 20, 22, 23]
    anums = list(reversed([26, 27, 29, 30, 32, 33, 35, 36, 37, 38, 40, 41, 43, 44, 46, 47]))
    expected = {str(n): (f'B{i}', 'bidirectional') for i, n in enumerate(bnums)}
    expected.update({str(n): (f'A{i}', 'bidirectional') for i, n in enumerate(anums)})
    expected.update({'1': ('T/~{R}1', 'input'), '24': ('T/~{R}2', 'input'),
                     '25': ('~{OE2}', 'input'), '48': ('~{OE1}', 'input')})
    expected.update({str(n): ('GND', 'power_in' if n == 4 else 'passive') for n in (4, 10, 15, 21, 28, 34, 39, 45)})
    expected.update({str(n): ('VCC', 'power_in' if n == 7 else 'passive') for n in (7, 18, 31, 42)})
    actual = {str(sx.value(p, 'number')): (str(sx.value(p, 'name')), str(p[1])) for p in pins}
    if len(pins) != 48 or actual != expected:
        raise ValueError('SN74LVCH16245A requires the reviewed 48-pin transceiver master')
    controls = {'1': '1DIR', '24': '2DIR', '25': '~{2OE}', '48': '~{1OE}'}
    for pin in pins:
        name, number = str(sx.value(pin, 'name')), str(sx.value(pin, 'number'))
        if name[0:1] in ('A', 'B') and name[1:].isdigit():
            index = int(name[1:])
            name = f'{1 + index // 8}{name[0]}{1 + index % 8}'
        elif number in controls:
            name = controls[number]
        sx.child(pin, 'name')[1] = sx.q(name)


def ti_sn74x1637x_symbol(symbol, edge_triggered):
    """Two eight-bit storage banks, either clocked flip-flops or level latches."""
    ti_sn74lvch16245a_symbol(copy.deepcopy(symbol))
    pins = [p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')]
    controls = {'1': '~{1OE}', '24': '~{2OE}',
                '25': '2CLK' if edge_triggered else '2LE',
                '48': '1CLK' if edge_triggered else '1LE'}
    for pin in pins:
        name, number = str(sx.value(pin, 'name')), str(sx.value(pin, 'number'))
        if name[0:1] in ('A', 'B') and name[1:].isdigit():
            index = int(name[1:])
            is_output = name[0] == 'B'
            name = f'{1 + index // 8}{"Q" if is_output else "D"}{1 + index % 8}'
            pin[1] = sx.Atom('tri_state' if is_output else 'input')
        elif number in controls:
            name = controls[number]
            if edge_triggered and number in {'25', '48'}:
                pin[2] = sx.Atom('clock')
        sx.child(pin, 'name')[1] = sx.q(name)


def ti_sn74x162244_symbol(symbol):
    """Derive four non-inverting buffers with independent active-low enables."""
    # Validate the entire numbered master pinout before changing its function.
    ti_sn74lvch16245a_symbol(copy.deepcopy(symbol))
    pins = [p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')]
    controls = {'1': '~{1OE}', '24': '~{4OE}', '25': '~{3OE}', '48': '~{2OE}'}
    for pin in pins:
        name, number = str(sx.value(pin, 'name')), str(sx.value(pin, 'number'))
        if name[0:1] in ('A', 'B') and name[1:].isdigit():
            index = int(name[1:])
            bank, channel = 1 + index // 4, 1 + index % 4
            is_output = name[0] == 'B'
            name = f'{bank}{"Y" if is_output else "A"}{channel}'
            pin[1] = sx.Atom('tri_state' if is_output else 'input')
        elif number in controls:
            name = controls[number]
        sx.child(pin, 'name')[1] = sx.q(name)


def nexperia_sot362_logic_symbol(symbol, family):
    """Use the reviewed equivalent logic with Nexperia's zero-based bank labels."""
    if family == 'buffer':
        ti_sn74x162244_symbol(symbol)
        letters = 'AY'
    elif family == 'transceiver':
        ti_sn74lvch16245a_symbol(symbol)
        letters = 'AB'
    elif family == 'flipflop':
        ti_sn74x1637x_symbol(symbol, True)
        letters = 'DQ'
    else:
        raise ValueError('Unsupported Nexperia SOT362 logic family')
    for unit in sx.children(symbol, 'symbol'):
        for pin in sx.children(unit, 'pin'):
            name = str(sx.value(pin, 'name'))
            if len(name) == 3 and name[0] in '1234' and name[1] in letters and name[2].isdigit():
                name = name[:2] + str(int(name[2]) - 1)
            elif family == 'flipflop' and name in {'1CLK', '2CLK'}:
                name = name[0] + 'CP'
            sx.child(pin, 'name')[1] = sx.q(name)


def onsemi_lcx16244_symbol(symbol):
    """Derive the four-bank onsemi buffer with global I/O names."""
    nexperia_sot362_logic_symbol(symbol, 'buffer')
    for unit in sx.children(symbol, 'symbol'):
        for pin in sx.children(unit, 'pin'):
            name = str(sx.value(pin, 'name'))
            if len(name) == 3 and name[0] in '1234' and name[1] in 'AY' and name[2].isdigit():
                name = ('I' if name[1] == 'A' else 'O') + str(int(name[2]) + 4 * (int(name[0]) - 1))
            elif name in {'~{1OE}', '~{2OE}', '~{3OE}', '~{4OE}'}:
                name = '~{OE' + name[2] + '}'
            sx.child(pin, 'name')[1] = sx.q(name)


def nexperia_164245_symbol(symbol):
    """Separate the A and B power domains of the dual-supply transceiver."""
    nexperia_sot362_logic_symbol(symbol, 'transceiver')
    pins = {str(sx.value(p, 'number')): p for u in sx.children(symbol, 'symbol') for p in sx.children(u, 'pin')}
    for number in ('7', '18', '31', '42'):
        pin = pins[number]
        rail_a = number in {'31', '42'}
        sx.child(pin, 'name')[1] = sx.q('VCC(A)' if rail_a else 'VCC(B)')
        sx.child(pin, 'at')[1] = sx.Atom('2.54' if rail_a else '-2.54')
        if number == '31':
            pin[1] = sx.Atom('power_in')
            hidden = sx.child(pin, 'hide')
            if hidden is not None:
                pin.remove(hidden)


def onsemi_lcx16374_symbol(symbol):
    """Derive the onsemi 16-bit flip-flop using its global I/O labels."""
    nexperia_sot362_logic_symbol(symbol, 'flipflop')
    for unit in sx.children(symbol, 'symbol'):
        for pin in sx.children(unit, 'pin'):
            name = str(sx.value(pin, 'name'))
            if len(name) == 3 and name[0] in '12' and name[1] in 'DQ' and name[2].isdigit():
                name = ('I' if name[1] == 'D' else 'O') + str(int(name[2]) + 8 * (int(name[0]) - 1))
            elif name in {'1CP', '2CP'}:
                name = 'CP' + name[0]
            elif name in {'~{1OE}', '~{2OE}'}:
                name = '~{OE' + name[2] + '}'
            sx.child(pin, 'name')[1] = sx.q(name)


def ti_sn74cbt3244_symbol(symbol):
    """Derive an eight-switch, two-enable symbol from the KiCad FET bus-switch graphic."""
    units = sx.children(symbol, 'symbol')
    pin_units = [unit for unit in units if sx.children(unit, 'pin')]
    if len(pin_units) != 1:
        raise ValueError('SN74CBT3244 requires one verified bus-switch pin unit')
    unit = pin_units[0]
    pins = sx.children(unit, 'pin')
    expected = {'1': ('NC', 'no_connect'), '12': ('GND', 'power_in'),
                '23': ('~{OE}', 'input'), '24': ('VCC', 'power_in')}
    expected.update({str(n + 1): (f'A{n}', 'passive') for n in range(1, 11)})
    expected.update({str(23 - n): (f'B{n}', 'passive') for n in range(1, 11)})
    actual = {sx.value(pin, 'number'): (sx.value(pin, 'name'), pin[1]) for pin in pins}
    if len(pins) != 24 or actual != expected:
        raise ValueError('SN74CBT3244 requires the reviewed 10-switch master pinout')
    enable = next(pin for pin in pins if sx.value(pin, 'number') == '23')
    second_enable = copy.deepcopy(enable)
    # Eight channels retain their paired positions, with two clearly labelled banks.
    for pin in pins:
        old = sx.value(pin, 'number')
        name = sx.value(pin, 'name')
        if old in {'1', '10', '11', '13', '14'}:
            unit.remove(pin)
            continue
        if name.startswith(('A', 'B')) and name[1:].isdigit():
            channel = int(name[1:])
            bank = 1 if channel <= 4 else 2
            index = channel if bank == 1 else channel - 4
            number = ({'A': [2, 4, 6, 8, 11, 13, 15, 17],
                       'B': [18, 16, 14, 12, 9, 7, 5, 3]}[name[0]])[channel - 1]
            sx.child(pin, 'name')[1] = sx.q(f'{bank}{name[0]}{index}')
            sx.child(pin, 'number')[1] = sx.q(str(number))
        elif old == '12':
            sx.child(pin, 'number')[1] = sx.q('10')
        elif old == '24':
            sx.child(pin, 'number')[1] = sx.q('20')
        elif old == '23':
            sx.child(pin, 'name')[1] = sx.q('1~{OE}')
            sx.child(pin, 'number')[1] = sx.q('1')
            sx.child(pin, 'at')[2] = sx.Atom('-10.16')
    sx.child(second_enable, 'name')[1] = sx.q('2~{OE}')
    sx.child(second_enable, 'number')[1] = sx.q('19')
    unit.append(second_enable)
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Value':
            sx.child(prop, 'at')[2] = sx.Atom('-25.4')


def ti_cc1020_symbol(symbol):
    """Represent the CC1020 RSS pins, including its exposed analog ground."""
    unit, = [u for u in sx.children(symbol, 'symbol') if sx.children(u, 'pin')]
    pins = sx.children(unit, 'pin')
    expected = {'1': 'QB', '2': 'QC', '3': 'QD', '4': 'QE', '5': 'QF',
                '6': 'QG', '7': 'QH', '8': 'GND', '9': "QH'", '10': '~{SRCLR}',
                '11': 'SRCLK', '12': 'RCLK', '13': '~{OE}', '14': 'SER', '15': 'QA', '16': 'VCC'}
    if len(pins) != 16 or {str(sx.value(p, 'number')): str(sx.value(p, 'name')) for p in pins} != expected:
        raise ValueError('CC1020 symbol requires the reviewed 595 master')
    left = [(1, 'PCLK', 'input'), (2, 'PDI', 'input'), (3, 'PDO', 'output'),
            (32, '~{PSEL}', 'input'), (7, 'DCLK', 'tri_state'), (8, 'DIO', 'bidirectional'),
            (9, 'LOCK', 'tri_state'), (14, 'LNA_EN', 'output'), (15, 'PA_EN', 'output'),
            (10, 'XOSC_Q1', 'input'), (11, 'XOSC_Q2', 'output'), (17, 'R_BIAS', 'passive'),
            (19, 'RF_IN', 'input'), (21, 'RF_OUT', 'output'), (24, 'VC', 'input'),
            (28, 'CHP_OUT', 'output')]
    right = [(5, 'DVDD', 'power_in'), (31, 'DVDD', 'power_in'),
             (12, 'AVDD', 'power_in'), (13, 'AVDD', 'power_in'), (16, 'AVDD', 'power_in'),
             (18, 'AVDD', 'power_in'), (20, 'AVDD', 'power_in'), (22, 'AVDD', 'power_in'),
             (23, 'AVDD', 'power_in'), (27, 'AVDD', 'power_in'), (29, 'AVDD', 'power_in'),
             (26, 'AD_REF', 'power_in'), (4, 'DGND', 'power_in'), (6, 'DGND', 'power_in'),
             (30, 'DGND', 'power_in'), (25, 'AGND', 'power_in'), (33, 'AGND_PAD', 'power_in')]
    specs = [(n, name, typ, -20.32, 19.05 - 2.54*i, 0) for i, (n, name, typ) in enumerate(left)]
    specs += [(n, name, typ, 20.32, 20.32 - 2.54*i, 180) for i, (n, name, typ) in enumerate(right)]
    templates = [copy.deepcopy(pins[i % len(pins)]) for i in range(len(specs))]
    for pin in pins:
        unit.remove(pin)
    for pin, (number, name, typ, x, y, angle) in zip(templates, specs):
        pin[1:3] = [sx.Atom(typ), sx.Atom('line')]
        sx.child(pin, 'at')[1:4] = [sx.Atom(str(x)), sx.Atom(str(round(y, 3))), sx.Atom(str(angle))]
        sx.child(pin, 'name')[1] = sx.q(name)
        sx.child(pin, 'number')[1] = sx.q(str(number))
        unit.append(pin)
    rects = [r for u in sx.children(symbol, 'symbol') for r in sx.children(u, 'rectangle')]
    if len(rects) != 1:
        raise ValueError('CC1020 requires the reviewed rectangular graphic')
    sx.child(rects[0], 'start')[1:3] = [sx.Atom('-17.78'), sx.Atom('22.86')]
    sx.child(rects[0], 'end')[1:3] = [sx.Atom('17.78'), sx.Atom('-22.86')]
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Reference':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-17.78'), sx.Atom('25.4')]
        elif prop[1] == 'Value':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-17.78'), sx.Atom('-26.67')]
        elif prop[1] == 'ki_keywords':
            prop[2] = sx.q('CC1020 sub-GHz RF transceiver RSS')


def infineon_ir2156_symbol(symbol):
    """Replace a guarded rectangular master with the IR2156 14-pin device."""
    unit, = [u for u in sx.children(symbol, 'symbol') if sx.children(u, 'pin')]
    pins = sx.children(unit, 'pin')
    expected = {'1': 'QB', '2': 'QC', '3': 'QD', '4': 'QE', '5': 'QF',
                '6': 'QG', '7': 'QH', '8': 'GND', '9': "QH'", '10': '~{SRCLR}',
                '11': 'SRCLK', '12': 'RCLK', '13': '~{OE}', '14': 'SER', '15': 'QA', '16': 'VCC'}
    if len(pins) != 16 or {str(sx.value(p, 'number')): str(sx.value(p, 'name')) for p in pins} != expected:
        raise ValueError('IR2156 symbol requires the reviewed 595 master')
    left = [(1, 'NC', 'no_connect'), (2, 'VCC', 'power_in'), (3, 'VDC', 'input'),
            (4, 'RT', 'passive'), (5, 'RPH', 'passive'), (6, 'CT', 'passive'), (7, 'CPH', 'passive')]
    right = [(14, 'VB', 'power_in'), (13, 'HO', 'output'), (12, 'VS', 'passive'),
             (11, 'LO', 'output'), (10, 'CS', 'input'), (9, 'SD', 'input'), (8, 'COM', 'power_in')]
    specs = [(n, name, typ, -15.24, 7.62 - 2.54*i, 0) for i, (n, name, typ) in enumerate(left)]
    specs += [(n, name, typ, 15.24, 7.62 - 2.54*i, 180) for i, (n, name, typ) in enumerate(right)]
    templates = [copy.deepcopy(pins[0]) for _ in specs]
    for pin in pins:
        unit.remove(pin)
    for pin, (number, name, typ, x, y, angle) in zip(templates, specs):
        pin[1:3] = [sx.Atom(typ), sx.Atom('line')]
        sx.child(pin, 'at')[1:4] = [sx.Atom(str(x)), sx.Atom(str(round(y, 3))), sx.Atom(str(angle))]
        sx.child(pin, 'name')[1] = sx.q(name)
        sx.child(pin, 'number')[1] = sx.q(str(number))
        unit.append(pin)
    rects = [r for u in sx.children(symbol, 'symbol') for r in sx.children(u, 'rectangle')]
    if len(rects) != 1:
        raise ValueError('IR2156 requires the reviewed rectangular graphic')
    sx.child(rects[0], 'start')[1:3] = [sx.Atom('-12.7'), sx.Atom('10.16')]
    sx.child(rects[0], 'end')[1:3] = [sx.Atom('12.7'), sx.Atom('-10.16')]
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Reference':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('12.7')]
        elif prop[1] == 'Value':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('-12.7')]
        elif prop[1] == 'ki_keywords':
            prop[2] = sx.q('IR2156 ballast controller half bridge driver')


def ti_tps60110_symbol(symbol):
    """Replace the guarded 595 graphic using TPS60110 SLVS215C p. 2."""
    unit, = [u for u in sx.children(symbol, 'symbol') if sx.children(u, 'pin')]
    pins = sx.children(unit, 'pin')
    expected = {'1': 'QB', '2': 'QC', '3': 'QD', '4': 'QE', '5': 'QF',
                '6': 'QG', '7': 'QH', '8': 'GND', '9': "QH'", '10': '~{SRCLR}',
                '11': 'SRCLK', '12': 'RCLK', '13': '~{OE}', '14': 'SER', '15': 'QA', '16': 'VCC'}
    if len(pins) != 16 or {str(sx.value(p, 'number')): str(sx.value(p, 'name')) for p in pins} != expected:
        raise ValueError('TPS60110 symbol requires the reviewed 595 master')
    left = [(2, 'SYNC', 'input'), (3, 'ENABLE', 'input'), (4, 'FB', 'input'),
            (19, 'CLK', 'input'), (18, 'COM', 'input'), (17, 'SKIP', 'input'),
            (6, 'C1+', 'passive'), (8, 'C1-', 'passive'),
            (15, 'C2+', 'passive'), (13, 'C2-', 'passive')]
    # The datasheet directs both OUT pins to be joined. Represent one as a
    # power output and the other as passive so that joining them does not
    # produce a spurious KiCad output-to-output ERC conflict.
    right = [(7, 'IN', 'power_in'), (14, 'IN', 'power_in'),
             (5, 'OUT', 'power_out'), (16, 'OUT', 'passive'),
             (1, 'GND', 'power_in'), (20, 'GND', 'power_in'),
             (9, 'PGND', 'power_in'), (10, 'PGND', 'power_in'),
             (11, 'PGND', 'power_in'), (12, 'PGND', 'power_in'),
             (21, 'PowerPAD', 'passive')]
    specs = [(n, name, typ, -15.24, 12.7 - 2.54*i, 0) for i, (n, name, typ) in enumerate(left)]
    specs += [(n, name, typ, 15.24, 12.7 - 2.54*i, 180) for i, (n, name, typ) in enumerate(right)]
    templates = [copy.deepcopy(pins[i % len(pins)]) for i in range(len(specs))]
    for pin in pins:
        unit.remove(pin)
    for pin, (number, name, typ, x, y, angle) in zip(templates, specs):
        pin[1:3] = [sx.Atom(typ), sx.Atom('line')]
        sx.child(pin, 'at')[1:4] = [sx.Atom(str(round(x, 3))), sx.Atom(str(round(y, 3))), sx.Atom(str(angle))]
        sx.child(pin, 'name')[1] = sx.q(name)
        sx.child(pin, 'number')[1] = sx.q(str(number))
        unit.append(pin)
    rects = [r for u in sx.children(symbol, 'symbol') for r in sx.children(u, 'rectangle')]
    if len(rects) != 1:
        raise ValueError('TPS60110 requires the reviewed rectangular graphic')
    sx.child(rects[0], 'start')[1:3] = [sx.Atom('-12.7'), sx.Atom('15.24')]
    sx.child(rects[0], 'end')[1:3] = [sx.Atom('12.7'), sx.Atom('-15.24')]
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Reference':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('16.51')]
        elif prop[1] == 'Value':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('-19.05')]
        elif prop[1] == 'ki_keywords':
            prop[2] = sx.q('TPS60110 charge pump PowerPAD')


def exar_sp3223_symbol(symbol):
    """Replace the guarded 595 rectangle with the SP3223E pin functions."""
    units = [unit for unit in sx.children(symbol, 'symbol') if sx.children(unit, 'pin')]
    if len(units) != 1:
        raise ValueError('SP3223E requires the reviewed 595 master')
    unit = units[0]
    pins = sx.children(unit, 'pin')
    expected = {'1': 'QB', '2': 'QC', '3': 'QD', '4': 'QE', '5': 'QF',
                '6': 'QG', '7': 'QH', '8': 'GND', '9': "QH'", '10': '~{SRCLR}',
                '11': 'SRCLK', '12': 'RCLK', '13': '~{OE}', '14': 'SER', '15': 'QA', '16': 'VCC'}
    if len(pins) != 16 or {str(sx.value(p, 'number')): str(sx.value(p, 'name')) for p in pins} != expected:
        raise ValueError('SP3223E requires the reviewed 595 master pinout')
    left = [(2, 'C1+', 'passive'), (4, 'C1-', 'passive'),
            (5, 'C2+', 'passive'), (6, 'C2-', 'passive'),
            (1, '~{EN}', 'input'), (14, '~{ONLINE}', 'input'),
            (20, '~{SHUTDOWN}', 'input'), (11, '~{STATUS}', 'output'),
            (13, 'T1IN', 'input'), (12, 'T2IN', 'input'),
            (15, 'R1OUT', 'tri_state'), (10, 'R2OUT', 'tri_state')]
    right = [(3, 'V+', 'power_out'), (7, 'V-', 'power_out'),
             (17, 'T1OUT', 'tri_state'), (8, 'T2OUT', 'tri_state'),
             (16, 'R1IN', 'input'), (9, 'R2IN', 'input')]
    specs = [(n, name, typ, -15.24, 13.97 - 2.54 * i, 0)
             for i, (n, name, typ) in enumerate(left)]
    specs += [(n, name, typ, 15.24, 11.43 - 2.54 * i, 180)
              for i, (n, name, typ) in enumerate(right)]
    specs += [(19, 'VCC', 'power_in', 0, 20.32, 270),
              (18, 'GND', 'power_in', 0, -20.32, 90)]
    templates = [copy.deepcopy(pins[i % len(pins)]) for i in range(len(specs))]
    for pin in pins:
        unit.remove(pin)
    for pin, (number, name, typ, x, y, angle) in zip(templates, specs):
        pin[1:3] = [sx.Atom(typ), sx.Atom('line')]
        sx.child(pin, 'at')[1:4] = [sx.Atom(str(round(x, 3))), sx.Atom(str(round(y, 3))), sx.Atom(str(angle))]
        sx.child(pin, 'name')[1] = sx.q(name)
        sx.child(pin, 'number')[1] = sx.q(str(number))
        unit.append(pin)
    rects = [r for u in sx.children(symbol, 'symbol') for r in sx.children(u, 'rectangle')]
    if len(rects) != 1:
        raise ValueError('SP3223E requires the reviewed 595 rectangular graphic')
    sx.child(rects[0], 'start')[1:3] = [sx.Atom('-12.7'), sx.Atom('17.78')]
    sx.child(rects[0], 'end')[1:3] = [sx.Atom('12.7'), sx.Atom('-17.78')]
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Reference':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('19.05')]
        elif prop[1] == 'Value':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('-22.86')]
        elif prop[1] == 'ki_keywords':
            prop[2] = sx.q('RS232 transceiver auto online')


def exar_sp3243_symbol(symbol):
    """Build SP3243E's 28-pin function graphic from the guarded master."""
    units = [u for u in sx.children(symbol, 'symbol') if sx.children(u, 'pin')]
    if len(units) != 1:
        raise ValueError('SP3243E requires the reviewed 595 master')
    unit = units[0]
    pins = sx.children(unit, 'pin')
    expected = {'1': 'QB', '2': 'QC', '3': 'QD', '4': 'QE', '5': 'QF',
                '6': 'QG', '7': 'QH', '8': 'GND', '9': "QH'", '10': '~{SRCLR}',
                '11': 'SRCLK', '12': 'RCLK', '13': '~{OE}', '14': 'SER', '15': 'QA', '16': 'VCC'}
    if len(pins) != 16 or {str(sx.value(p, 'number')): str(sx.value(p, 'name')) for p in pins} != expected:
        raise ValueError('SP3243E requires the reviewed 595 master pinout')
    left = [(28, 'C1+', 'passive'), (24, 'C1-', 'passive'), (1, 'C2+', 'passive'), (2, 'C2-', 'passive'),
            (23, '~{ONLINE}', 'input'), (22, '~{SHUTDOWN}', 'input'), (21, '~{STATUS}', 'output'),
            (14, 'T1IN', 'input'), (13, 'T2IN', 'input'), (12, 'T3IN', 'input'),
            (19, 'R1OUT', 'tri_state'), (18, 'R2OUT', 'tri_state'), (17, 'R3OUT', 'tri_state'),
            (16, 'R4OUT', 'tri_state'), (15, 'R5OUT', 'tri_state')]
    right = [(27, 'V+', 'power_out'), (3, 'V-', 'power_out'),
             (9, 'T1OUT', 'tri_state'), (10, 'T2OUT', 'tri_state'), (11, 'T3OUT', 'tri_state'),
             (4, 'R1IN', 'input'), (5, 'R2IN', 'input'), (6, 'R3IN', 'input'),
             (7, 'R4IN', 'input'), (8, 'R5IN', 'input'), (20, '~{R2OUT}', 'output')]
    specs = [(n, name, typ, -15.24, 17.78 - 2.54 * i, 0) for i, (n, name, typ) in enumerate(left)]
    specs += [(n, name, typ, 15.24, 12.7 - 2.54 * i, 180) for i, (n, name, typ) in enumerate(right)]
    specs += [(26, 'VCC', 'power_in', 0, 22.86, 270), (25, 'GND', 'power_in', 0, -22.86, 90)]
    templates = [copy.deepcopy(pins[i % len(pins)]) for i in range(len(specs))]
    for pin in pins:
        unit.remove(pin)
    for pin, (number, name, typ, x, y, angle) in zip(templates, specs):
        pin[1:3] = [sx.Atom(typ), sx.Atom('line')]
        sx.child(pin, 'at')[1:4] = [sx.Atom(str(round(x, 3))), sx.Atom(str(round(y, 3))), sx.Atom(str(angle))]
        sx.child(pin, 'name')[1] = sx.q(name)
        sx.child(pin, 'number')[1] = sx.q(str(number))
        unit.append(pin)
    rects = [r for u in sx.children(symbol, 'symbol') for r in sx.children(u, 'rectangle')]
    if len(rects) != 1:
        raise ValueError('SP3243E requires the reviewed 595 rectangular graphic')
    sx.child(rects[0], 'start')[1:3] = [sx.Atom('-12.7'), sx.Atom('20.32')]
    sx.child(rects[0], 'end')[1:3] = [sx.Atom('12.7'), sx.Atom('-20.32')]
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Reference':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('21.59')]
        elif prop[1] == 'Value':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('-25.4')]
        elif prop[1] == 'ki_keywords':
            prop[2] = sx.q('RS232 transceiver auto online shutdown')


def adi_adm213_symbol(symbol):
    """Build the ADM213E pinout from the guarded rectangular master."""
    units = [u for u in sx.children(symbol, 'symbol') if sx.children(u, 'pin')]
    if len(units) != 1:
        raise ValueError('ADM213E requires the reviewed 595 master')
    unit = units[0]
    pins = sx.children(unit, 'pin')
    expected = {'1': 'QB', '2': 'QC', '3': 'QD', '4': 'QE', '5': 'QF',
                '6': 'QG', '7': 'QH', '8': 'GND', '9': "QH'", '10': '~{SRCLR}',
                '11': 'SRCLK', '12': 'RCLK', '13': '~{OE}', '14': 'SER', '15': 'QA', '16': 'VCC'}
    if len(pins) != 16 or {str(sx.value(p, 'number')): str(sx.value(p, 'name')) for p in pins} != expected:
        raise ValueError('ADM213E requires the reviewed 595 master pinout')
    left = [(12, 'C1+', 'passive'), (14, 'C1-', 'passive'),
            (15, 'C2+', 'passive'), (16, 'C2-', 'passive'),
            (24, 'EN', 'input'), (25, '~{SHDN}', 'input'),
            (7, 'T1IN', 'input'), (6, 'T2IN', 'input'), (20, 'T3IN', 'input'), (21, 'T4IN', 'input'),
            (8, 'R1OUT', 'tri_state'), (5, 'R2OUT', 'tri_state'), (26, 'R3OUT', 'tri_state'),
            (22, 'R4OUT', 'tri_state'), (19, 'R5OUT', 'tri_state')]
    right = [(13, 'V+', 'power_out'), (17, 'V-', 'power_out'),
             (2, 'T1OUT', 'tri_state'), (3, 'T2OUT', 'tri_state'),
             (1, 'T3OUT', 'tri_state'), (28, 'T4OUT', 'tri_state'),
             (9, 'R1IN', 'input'), (4, 'R2IN', 'input'), (27, 'R3IN', 'input'),
             (23, 'R4IN', 'input'), (18, 'R5IN', 'input')]
    specs = [(n, name, typ, -15.24, 17.78 - 2.54 * i, 0) for i, (n, name, typ) in enumerate(left)]
    specs += [(n, name, typ, 15.24, 12.7 - 2.54 * i, 180) for i, (n, name, typ) in enumerate(right)]
    specs += [(11, 'VCC', 'power_in', 0, 22.86, 270), (10, 'GND', 'power_in', 0, -22.86, 90)]
    templates = [copy.deepcopy(pins[i % len(pins)]) for i in range(len(specs))]
    for pin in pins:
        unit.remove(pin)
    for pin, (number, name, typ, x, y, angle) in zip(templates, specs):
        pin[1:3] = [sx.Atom(typ), sx.Atom('line')]
        sx.child(pin, 'at')[1:4] = [sx.Atom(str(round(x, 3))), sx.Atom(str(round(y, 3))), sx.Atom(str(angle))]
        sx.child(pin, 'name')[1] = sx.q(name)
        sx.child(pin, 'number')[1] = sx.q(str(number))
        unit.append(pin)
    rects = [r for u in sx.children(symbol, 'symbol') for r in sx.children(u, 'rectangle')]
    if len(rects) != 1:
        raise ValueError('ADM213E requires the reviewed 595 rectangular graphic')
    sx.child(rects[0], 'start')[1:3] = [sx.Atom('-12.7'), sx.Atom('20.32')]
    sx.child(rects[0], 'end')[1:3] = [sx.Atom('12.7'), sx.Atom('-20.32')]
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Reference':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('21.59')]
        elif prop[1] == 'Value':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('-25.4')]
        elif prop[1] == 'ki_keywords':
            prop[2] = sx.q('RS232 transceiver shutdown receiver enable')


def nxp_sja1000_symbol(symbol):
    """Build the reviewed SJA1000 pin graphic from a guarded KiCad rectangle."""
    units = [u for u in sx.children(symbol, 'symbol') if sx.children(u, 'pin')]
    if len(units) != 1:
        raise ValueError('SJA1000 requires the reviewed 595 master')
    unit = units[0]
    pins = sx.children(unit, 'pin')
    expected = {'1': 'QB', '2': 'QC', '3': 'QD', '4': 'QE', '5': 'QF',
                '6': 'QG', '7': 'QH', '8': 'GND', '9': "QH'", '10': '~{SRCLR}',
                '11': 'SRCLK', '12': 'RCLK', '13': '~{OE}', '14': 'SER', '15': 'QA', '16': 'VCC'}
    if len(pins) != 16 or {str(sx.value(p, 'number')): str(sx.value(p, 'name')) for p in pins} != expected:
        raise ValueError('SJA1000 requires the reviewed 595 master pinout')
    # Datasheet p. 5: RD is active low only in Intel mode; E is active high
    # in Motorola mode. Pin 6 is WR_N or the Motorola RD/WR direction signal.
    left = [(23, 'AD0', 'bidirectional'), (24, 'AD1', 'bidirectional'),
            (25, 'AD2', 'bidirectional'), (26, 'AD3', 'bidirectional'),
            (27, 'AD4', 'bidirectional'), (28, 'AD5', 'bidirectional'),
            (1, 'AD6', 'bidirectional'), (2, 'AD7', 'bidirectional'),
            (3, 'ALE/AS', 'input'), (4, '~{CS}', 'input'),
            (5, '~{RD}/E', 'input'), (6, '~{WR}/RD_WR', 'input'),
            (11, 'MODE', 'input'), (9, 'XTAL1', 'input')]
    right = [(10, 'XTAL2', 'passive'), (7, 'CLKOUT', 'output'),
             (13, 'TX0', 'passive'), (14, 'TX1', 'passive'),
             (19, 'RX0', 'input'), (20, 'RX1', 'input'),
             (16, '~{INT}', 'open_collector'), (17, '~{RST}', 'input')]
    specs = [(n, name, typ, -15.24, 16.51 - 2.54 * i, 0)
             for i, (n, name, typ) in enumerate(left)]
    specs += [(n, name, typ, 15.24, 12.7 - 2.54 * i, 180)
              for i, (n, name, typ) in enumerate(right)]
    specs += [(22, 'VDD1', 'power_in', -5.08, 22.86, 270),
              (18, 'VDD2', 'power_in', 0, 22.86, 270),
              (12, 'VDD3', 'power_in', 5.08, 22.86, 270),
              (8, 'VSS1', 'power_in', -5.08, -22.86, 90),
              (21, 'VSS2', 'power_in', 0, -22.86, 90),
              (15, 'VSS3', 'power_in', 5.08, -22.86, 90)]
    templates = [copy.deepcopy(pins[i % len(pins)]) for i in range(len(specs))]
    for pin in pins:
        unit.remove(pin)
    for pin, (number, name, typ, x, y, angle) in zip(templates, specs):
        pin[1:3] = [sx.Atom(typ), sx.Atom('line')]
        sx.child(pin, 'at')[1:4] = [sx.Atom(str(round(x, 3))), sx.Atom(str(round(y, 3))), sx.Atom(str(angle))]
        sx.child(pin, 'name')[1] = sx.q(name)
        sx.child(pin, 'number')[1] = sx.q(str(number))
        unit.append(pin)
    rects = [r for u in sx.children(symbol, 'symbol') for r in sx.children(u, 'rectangle')]
    if len(rects) != 1:
        raise ValueError('SJA1000 requires the reviewed 595 rectangular graphic')
    sx.child(rects[0], 'start')[1:3] = [sx.Atom('-12.7'), sx.Atom('20.32')]
    sx.child(rects[0], 'end')[1:3] = [sx.Atom('12.7'), sx.Atom('-20.32')]
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Reference':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('21.59')]
        elif prop[1] == 'Value':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('-25.4')]
        elif prop[1] == 'ki_keywords':
            prop[2] = sx.q('CAN controller microcontroller bus')


def tactile_four_terminal_symbol(symbol):
    """Stack the two physical contacts on each side of the SPST switch."""
    units = [u for u in sx.children(symbol, 'symbol') if sx.children(u, 'pin')]
    if len(units) != 1:
        raise ValueError('Four-terminal tactile switch requires the reviewed SW_Push master')
    unit = units[0]
    pins = sx.children(unit, 'pin')
    signature = {sx.value(p, 'number'): (sx.value(p, 'name'), str(p[1]),
                 tuple(str(v) for v in sx.child(p, 'at')[1:])) for p in pins}
    expected = {'1': ('1', 'passive', ('-5.08', '0', '0')),
                '2': ('2', 'passive', ('5.08', '0', '180'))}
    if len(pins) != 2 or signature != expected:
        raise ValueError('Four-terminal tactile switch requires the reviewed SW_Push master')
    by_number = {sx.value(p, 'number'): p for p in pins}
    left = copy.deepcopy(by_number['1'])
    right = copy.deepcopy(by_number['2'])
    sx.child(by_number['2'], 'number')[1] = sx.q('3')
    sx.child(by_number['2'], 'name')[1] = sx.q('3')
    sx.child(left, 'number')[1] = sx.q('2')
    sx.child(left, 'name')[1] = sx.q('2')
    sx.child(right, 'number')[1] = sx.q('4')
    sx.child(right, 'name')[1] = sx.q('4')
    unit.extend([left, right])
    for prop in sx.children(symbol, 'property'):
        if prop[1] in ('Reference', 'Value'):
            sx.child(prop, 'at')[1:3] = [sx.Atom('0'), sx.Atom('5.08' if prop[1] == 'Reference' else '-5.08')]
            effects = sx.child(prop, 'effects')
            justify = sx.child(effects, 'justify')
            if justify:
                effects.remove(justify)


def ams_ccs811_symbol(symbol):
    """Keep the reviewed pinout and move fields clear of the supply pins."""
    pins = [p for unit in sx.children(symbol, 'symbol') for p in sx.children(unit, 'pin')]
    expected = {'1': ('ADDR', 'input'), '2': ('~{RESET}', 'input'),
                '3': ('~{INT}', 'output'), '4': ('PWM', 'output'),
                '5': ('Sense', 'bidirectional'), '6': ('VDD', 'power_in'),
                '7': ('~{WAKE}', 'input'), '8': ('AUX', 'input'),
                '9': ('SDA', 'bidirectional'), '10': ('SCL', 'input'),
                '11': ('GND', 'power_in')}
    if len(pins) != 11 or {sx.value(p, 'number'): (sx.value(p, 'name'), str(p[1])) for p in pins} != expected:
        raise ValueError('CCS811 requires the reviewed sensor master pinout')
    for prop in sx.children(symbol, 'property'):
        if prop[1] in ('Reference', 'Value'):
            sx.child(prop, 'at')[1:3] = [sx.Atom('0'), sx.Atom('17.78' if prop[1] == 'Reference' else '-17.78')]
            effects = sx.child(prop, 'effects')
            justify = sx.child(effects, 'justify')
            if justify:
                effects.remove(justify)


def vishay_tcrt5000l_symbol(symbol):
    """Assign the reviewed footprint's numbered pads to the sensor functions."""
    pins = [p for unit in sx.children(symbol, 'symbol') for p in sx.children(unit, 'pin')]
    expected = {'1': ('A', 'passive'), '2': ('K', 'passive'),
                '3': ('C', 'open_collector'), '4': ('E', 'open_emitter')}
    if len(pins) != 4 or {sx.value(p, 'number'): (sx.value(p, 'name'), str(p[1])) for p in pins} != expected:
        raise ValueError('TCRT5000L requires the reviewed CNY70 master pinout')
    numbers = {'A': '4', 'K': '3', 'C': '1', 'E': '2'}
    for pin in pins:
        sx.child(pin, 'number')[1] = sx.q(numbers[sx.value(pin, 'name')])
    for prop in sx.children(symbol, 'property'):
        if prop[1] in ('Reference', 'Value'):
            sx.child(prop, 'at')[1:3] = [sx.Atom('0'), sx.Atom('7.62' if prop[1] == 'Reference' else '-7.62')]
            effects = sx.child(prop, 'effects')
            justify = sx.child(effects, 'justify')
            if justify:
                effects.remove(justify)


def corechips_sl21a_symbol(symbol):
    """Replace a guarded 595 master with the SL2.1A SOP16 function diagram."""
    units = [unit for unit in sx.children(symbol, 'symbol') if sx.children(unit, 'pin')]
    if len(units) != 1:
        raise ValueError('SL2.1A requires the reviewed 595 master')
    pins = sx.children(units[0], 'pin')
    expected = {'1': ('QB', 'tri_state'), '2': ('QC', 'tri_state'),
                '3': ('QD', 'tri_state'), '4': ('QE', 'tri_state'),
                '5': ('QF', 'tri_state'), '6': ('QG', 'tri_state'),
                '7': ('QH', 'tri_state'), '8': ('GND', 'power_in'),
                '9': ("QH'", 'output'), '10': ('~{SRCLR}', 'input'),
                '11': ('SRCLK', 'input'), '12': ('RCLK', 'input'),
                '13': ('~{OE}', 'input'), '14': ('SER', 'input'),
                '15': ('QA', 'tri_state'), '16': ('VCC', 'power_in')}
    if len(pins) != 16 or {sx.value(p, 'number'): (sx.value(p, 'name'), str(p[1])) for p in pins} != expected:
        raise ValueError('SL2.1A requires the reviewed 595 master pinout')
    spec = [
        (9, 'UDM', 'bidirectional', -15.24, 7.62, 0),
        (10, 'UDP', 'bidirectional', -15.24, 5.08, 0),
        (16, 'XIN', 'input', -15.24, -5.08, 0),
        (15, 'XOUT', 'output', -15.24, -7.62, 0),
        (7, 'DM1', 'bidirectional', 15.24, 8.89, 180),
        (8, 'DP1', 'bidirectional', 15.24, 6.35, 180),
        (5, 'DM2', 'bidirectional', 15.24, 3.81, 180),
        (6, 'DP2', 'bidirectional', 15.24, 1.27, 180),
        (3, 'DM3', 'bidirectional', 15.24, -1.27, 180),
        (4, 'DP3', 'bidirectional', 15.24, -3.81, 180),
        (1, 'DM4', 'bidirectional', 15.24, -6.35, 180),
        (2, 'DP4', 'bidirectional', 15.24, -8.89, 180),
        (11, 'VCC5', 'power_in', 0, 15.24, 270),
        (12, 'VSS', 'power_in', 0, -15.24, 90),
        (13, 'VDD33', 'power_out', -5.08, -15.24, 90),
        (14, 'VDD18', 'power_out', 5.08, -15.24, 90),
    ]
    for pin, (number, name, pin_type, x, y, angle) in zip(pins, spec):
        pin[1:3] = [sx.Atom(pin_type), sx.Atom('line')]
        sx.child(pin, 'at')[1:4] = [sx.Atom(str(x)), sx.Atom(str(y)), sx.Atom(str(angle))]
        sx.child(pin, 'name')[1] = sx.q(name)
        sx.child(pin, 'number')[1] = sx.q(str(number))
    rects = [rect for unit in sx.children(symbol, 'symbol') for rect in sx.children(unit, 'rectangle')]
    if len(rects) != 1:
        raise ValueError('SL2.1A requires the reviewed 595 rectangular graphic')
    sx.child(rects[0], 'start')[1:3] = [sx.Atom('-12.7'), sx.Atom('12.7')]
    sx.child(rects[0], 'end')[1:3] = [sx.Atom('12.7'), sx.Atom('-12.7')]
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Reference':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('13.97')]
        elif prop[1] == 'Value':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('-19.05')]
        elif prop[1] == 'ki_keywords':
            prop[2] = sx.q('USB 2.0 four port hub')


def cypress_cy2308_symbol(symbol):
    """Replace a guarded 595 graphic with the CY2308's explicit clock pins."""
    units = [unit for unit in sx.children(symbol, 'symbol') if sx.children(unit, 'pin')]
    if len(units) != 1:
        raise ValueError('CY2308 requires the reviewed 595 master')
    unit = units[0]
    pins = sx.children(unit, 'pin')
    expected = {'1': 'QB', '2': 'QC', '3': 'QD', '4': 'QE', '5': 'QF',
                '6': 'QG', '7': 'QH', '8': 'GND', '9': "QH'", '10': '~{SRCLR}',
                '11': 'SRCLK', '12': 'RCLK', '13': '~{OE}', '14': 'SER',
                '15': 'QA', '16': 'VCC'}
    if len(pins) != 16 or {str(sx.value(p, 'number')): str(sx.value(p, 'name')) for p in pins} != expected:
        raise ValueError('CY2308 requires the reviewed 595 master pinout')
    spec = [
        (1, 'REF', 'input', -15.24, 7.62, 0), (16, 'FBK', 'input', -15.24, 2.54, 0),
        (8, 'S2', 'input', -15.24, -2.54, 0), (9, 'S1', 'input', -15.24, -7.62, 0),
        (2, 'CLKA1', 'tri_state', 15.24, 10.16, 180), (3, 'CLKA2', 'tri_state', 15.24, 7.62, 180),
        (14, 'CLKA3', 'tri_state', 15.24, 5.08, 180), (15, 'CLKA4', 'tri_state', 15.24, 2.54, 180),
        (6, 'CLKB1', 'tri_state', 15.24, 0, 180), (7, 'CLKB2', 'tri_state', 15.24, -2.54, 180),
        (10, 'CLKB3', 'tri_state', 15.24, -5.08, 180), (11, 'CLKB4', 'tri_state', 15.24, -7.62, 180),
        (4, 'VDD', 'power_in', -2.54, 15.24, 270), (13, 'VDD', 'power_in', 2.54, 15.24, 270),
        (5, 'GND', 'power_in', -2.54, -15.24, 90), (12, 'GND', 'power_in', 2.54, -15.24, 90),
    ]
    for pin, (number, name, pin_type, x, y, angle) in zip(pins, spec):
        pin[1:3] = [sx.Atom(pin_type), sx.Atom('line')]
        sx.child(pin, 'at')[1:4] = [sx.Atom(str(x)), sx.Atom(str(y)), sx.Atom(str(angle))]
        sx.child(pin, 'name')[1] = sx.q(name)
        sx.child(pin, 'number')[1] = sx.q(str(number))
    rects = [rect for child in sx.children(symbol, 'symbol') for rect in sx.children(child, 'rectangle')]
    if len(rects) != 1:
        raise ValueError('CY2308 requires the reviewed 595 rectangular graphic')
    sx.child(rects[0], 'start')[1:3] = [sx.Atom('-12.7'), sx.Atom('12.7')]
    sx.child(rects[0], 'end')[1:3] = [sx.Atom('12.7'), sx.Atom('-12.7')]
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Reference':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('13.97')]
        elif prop[1] == 'Value':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-12.7'), sx.Atom('-17.78')]
        elif prop[1] == 'ki_keywords':
            prop[2] = sx.q('clock buffer PLL zero delay')


def ti_tpic6b595_symbol(symbol):
    """Derive TI's 20-pin open-drain power shift register from the KiCad 595 graphic."""
    units = [unit for unit in sx.children(symbol, 'symbol') if sx.children(unit, 'pin')]
    if len(units) != 1:
        raise ValueError('TPIC6B595 requires one verified 595 pin unit')
    unit = units[0]
    pins = sx.children(unit, 'pin')
    expected = {'1': ('QB', 'tri_state'), '2': ('QC', 'tri_state'),
                '3': ('QD', 'tri_state'), '4': ('QE', 'tri_state'),
                '5': ('QF', 'tri_state'), '6': ('QG', 'tri_state'),
                '7': ('QH', 'tri_state'), '8': ('GND', 'power_in'),
                '9': ("QH'", 'output'), '10': ('~{SRCLR}', 'input'),
                '11': ('SRCLK', 'input'), '12': ('RCLK', 'input'),
                '13': ('~{OE}', 'input'), '14': ('SER', 'input'),
                '15': ('QA', 'tri_state'), '16': ('VCC', 'power_in')}
    if len(pins) != 16 or {sx.value(p, 'number'): (sx.value(p, 'name'), p[1]) for p in pins} != expected:
        raise ValueError('TPIC6B595 requires the reviewed KiCad 595 master pinout')
    mapping = {'QA': ('4', 'DRAIN0'), 'QB': ('5', 'DRAIN1'), 'QC': ('6', 'DRAIN2'),
               'QD': ('7', 'DRAIN3'), 'QE': ('14', 'DRAIN4'), 'QF': ('15', 'DRAIN5'),
               'QG': ('16', 'DRAIN6'), 'QH': ('17', 'DRAIN7'),
               'GND': ('10', 'GND'), "QH'": ('18', 'SER_OUT'),
               '~{SRCLR}': ('8', '~{SRCLR}'), 'SRCLK': ('13', 'SRCK'),
               'RCLK': ('12', 'RCK'), '~{OE}': ('9', '~{G}'),
               'SER': ('3', 'SER_IN'), 'VCC': ('2', 'VCC')}
    ground = next(p for p in pins if sx.value(p, 'name') == 'GND')
    serial = next(p for p in pins if sx.value(p, 'name') == 'SER')
    grounds = [copy.deepcopy(ground), copy.deepcopy(ground)]
    no_connects = [copy.deepcopy(serial), copy.deepcopy(serial)]
    for pin in pins:
        old_name = sx.value(pin, 'name')
        number, name = mapping[old_name]
        sx.child(pin, 'number')[1] = sx.q(number)
        sx.child(pin, 'name')[1] = sx.q(name)
        if old_name in {'QA', 'QB', 'QC', 'QD', 'QE', 'QF', 'QG', 'QH'}:
            pin[1] = sx.Atom('open_collector')
    sx.child(ground, 'at')[1] = sx.Atom('-2.54')
    for pin, number, x in zip(grounds, ('11', '19'), ('0', '2.54')):
        sx.child(pin, 'number')[1] = sx.q(number)
        sx.child(pin, 'at')[1] = sx.Atom(x)
        unit.append(pin)
    for pin, number, y in zip(no_connects, ('1', '20'), ('-10.16', '-12.7')):
        pin[1] = sx.Atom('no_connect')
        sx.child(pin, 'number')[1] = sx.q(number)
        sx.child(pin, 'name')[1] = sx.q('NC')
        sx.child(pin, 'at')[2] = sx.Atom(y)
        unit.append(pin)
    rectangles = [item for unit in sx.children(symbol, 'symbol')
                  for item in sx.children(unit, 'rectangle')]
    if len(rectangles) != 1:
        raise ValueError('TPIC6B595 requires the reviewed rectangular 595 graphic')
    sx.child(rectangles[0], 'start')[1:3] = [sx.Atom('-10.16'), sx.Atom('17.78')]
    sx.child(rectangles[0], 'end')[1:3] = [sx.Atom('10.16'), sx.Atom('-20.32')]
    for pin in sx.children(unit, 'pin'):
        at = sx.child(pin, 'at')
        if at[3] == '0':
            at[1] = sx.Atom('-12.7')
        elif at[3] == '180':
            at[1] = sx.Atom('12.7')
        elif at[3] == '90':
            at[2] = sx.Atom('-22.86')
        elif at[3] == '270':
            at[2] = sx.Atom('20.32')
    for prop in sx.children(symbol, 'property'):
        if prop[1] == 'Reference':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-10.16'), sx.Atom('19.05')]
        elif prop[1] == 'Value':
            sx.child(prop, 'at')[1:3] = [sx.Atom('-10.16'), sx.Atom('-27.94')]


def mdd_sm4007pl_lands(master):
    """Apply MDD SM4007PL's SOD-123FL reference pads and maximum-body courtyard."""
    result = copy.deepcopy(master)
    pads = sx.children(result, 'pad')
    geometry = {(str(p[1]), tuple(map(float, sx.child(p, 'at')[1:3])),
                 tuple(map(float, sx.child(p, 'size')[1:3]))) for p in pads}
    if (len(pads) != 2 or geometry != {('1', (-1.4, 0.0), (1.1, 1.1)),
                                      ('2', (1.4, 0.0), (1.1, 1.1))}
            or any(str(p[2]) != 'smd' for p in pads)):
        raise ValueError('MDD lands require the reviewed SOD-123F pads')
    courtyard = [x for x in result if sx.tag(x) == 'fp_line' and sx.value(x, 'layer') == 'F.CrtYd']
    ends = {tuple(map(float, sx.child(x, end)[1:3])) for x in courtyard for end in ('start', 'end')}
    if len(courtyard) != 4 or ends != {(-2.2, -1.15), (-2.2, 1.15), (2.2, -1.15), (2.2, 1.15)}:
        raise ValueError('MDD lands require the reviewed SOD-123F courtyard')
    silk = [x for x in result if sx.tag(x) == 'fp_line' and sx.value(x, 'layer') == 'F.SilkS']
    if (len(silk) != 3 or sum(float(sx.child(x, end)[1]) == -2.21
                              for x in silk for end in ('start', 'end')) != 4):
        raise ValueError('MDD lands require the reviewed cathode silkscreen')
    for pad in pads:
        sx.child(pad, 'at')[1:3] = [sx.Atom('-1.6' if str(pad[1]) == '1' else '1.6'), sx.Atom('0')]
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.2'), sx.Atom('1.2')]
        pad[3] = sx.Atom('rect')
        pad[:] = [item for item in pad if sx.tag(item) != 'roundrect_rratio']
    for line in courtyard:
        for end in ('start', 'end'):
            point = sx.child(line, end)
            point[1] = sx.Atom('-2.5' if float(point[1]) < 0 else '2.5')
            point[2] = sx.Atom('-1.25' if float(point[2]) < 0 else '1.25')
    # Move the cathode bar clear of the enlarged pad and preserve the outline.
    for line in silk:
        for end in ('start', 'end'):
            point = sx.child(line, end)
            if float(point[1]) == -2.21:
                point[1] = sx.Atom('-2.4')
    return result


def hottech_1n5819ws_lands(master):
    """Use Hottech's reference SOD-323 lands and a maximum-envelope courtyard."""
    result = copy.deepcopy(master)
    pads = sx.children(result, 'pad')
    geometry = {(str(p[1]), tuple(map(float, sx.child(p, 'at')[1:3])),
                 tuple(map(float, sx.child(p, 'size')[1:3]))) for p in pads}
    if (len(pads) != 2 or geometry != {('1', (-1.05, 0.0), (0.6, 0.45)),
                                      ('2', (1.05, 0.0), (0.6, 0.45))}
            or any(str(p[2]) != 'smd' for p in pads)):
        raise ValueError('Hottech lands require the reviewed SOD-323 pads')
    courtyard = [x for x in result if sx.tag(x) == 'fp_line' and sx.value(x, 'layer') == 'F.CrtYd']
    ends = {tuple(map(float, sx.child(x, end)[1:3])) for x in courtyard for end in ('start', 'end')}
    if len(courtyard) != 4 or ends != {(-1.6, -0.95), (-1.6, 0.95), (1.6, -0.95), (1.6, 0.95)}:
        raise ValueError('Hottech lands require the reviewed SOD-323 courtyard')
    for pad in pads:
        sx.child(pad, 'at')[1:3] = [sx.Atom('-1.075' if str(pad[1]) == '1' else '1.075'), sx.Atom('0')]
        sx.child(pad, 'size')[1:3] = [sx.Atom('0.7'), sx.Atom('0.7')]
        pad[3] = sx.Atom('rect')
        pad[:] = [item for item in pad if sx.tag(item) != 'roundrect_rratio']
    for line in courtyard:
        for end in ('start', 'end'):
            point = sx.child(line, end)
            point[1] = sx.Atom('-1.7' if float(point[1]) < 0 else '1.7')
    return result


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


def ti_dw_courtyard(master, pin_count):
    """Retain SOIC-wide lands, allowing 0.25 mm around TI's max DW envelope."""
    if pin_count not in (16, 20, 24):
        raise ValueError('Unsupported TI DW package')
    row_count = pin_count // 2
    first_y = round(-(row_count - 1) * 1.27 / 2, 3)
    end_y = {16: 5.65, 20: 6.9, 24: 8.2}[pin_count]
    pads = sx.children(master, 'pad')
    expected = {str(n): (-4.65, round(first_y + (n - 1) * 1.27, 3))
                for n in range(1, row_count + 1)}
    expected.update({str(n): (4.65, round(-first_y - (n - row_count - 1) * 1.27, 3))
                     for n in range(row_count + 1, pin_count + 1)})
    if (len(pads) != pin_count or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [2.05, 0.6]
                   for p in pads)):
        raise ValueError('TI DW courtyard requires the reviewed SOIC-wide pad geometry')
    courtyard = [item for item in master if isinstance(item, list)
                 and sx.value(item, 'layer') == 'F.CrtYd']
    if (len(courtyard) != 12 or any(sx.tag(item) != 'fp_line' for item in courtyard)
            or any(abs(float(sx.child(item, end)[1])) > 5.95
                   or abs(float(sx.child(item, end)[2])) > end_y
                   for item in courtyard for end in ('start', 'end'))):
        raise ValueError('TI DW courtyard requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    result[:] = [item for item in result if not (isinstance(item, list)
                 and sx.value(item, 'layer') == 'F.CrtYd')]
    # 5.675 mm outer pad edge + 0.25; body maximum + 0.15 end protrusion + 0.25.
    result.append(sx.parse(f'(fp_rect (start -5.95 -{end_y}) (end 5.95 {end_y}) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def ti_dw24_courtyard(master):
    return ti_dw_courtyard(master, 24)


def vishay_sfh6106_symbol(symbol):
    """Use the PC817 graphic with SFH6106's reversed output pin numbers."""
    pins = [pin for unit in sx.children(symbol, 'symbol') for pin in sx.children(unit, 'pin')]
    expected = {'1': (-7.62, 2.54), '2': (-7.62, -2.54),
                '3': (7.62, -2.54), '4': (7.62, 2.54)}
    if (len(pins) != 4 or {str(sx.value(p, 'number')): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pins} != expected):
        raise ValueError('SFH6106 requires the reviewed PC817 symbol')
    for pin in pins:
        number = sx.child(pin, 'number')
        if str(number[1]) in ('3', '4'):
            number[1] = sx.q('4' if str(number[1]) == '3' else '3')


def vishay_sfh6106_lands(master):
    """Vishay SFH6106 datasheet p7 SMD pads and maximum-body courtyard."""
    pads = sx.children(master, 'pad')
    expected = {'1': (-4.765, -1.27), '2': (-4.765, 1.27),
                '3': (4.765, 1.27), '4': (4.765, -1.27)}
    if (len(pads) != 4 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.5, 1.78] for p in pads)):
        raise ValueError('SFH6106 requires the reviewed SMDIP-4 master')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-4.76' if int(str(pad[1])) <= 2 else '4.76')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.52'), sx.Atom('1.78')]
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -5.8 -2.7) (end 5.8 2.7) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def liteon_ltv217_lands(master):
    """Allow LTV-217 lead-width and pitch tolerances and maximum body."""
    pads = sx.children(master, 'pad')
    expected = {'1': (-3.1875, -.635), '2': (-3.1875, .635),
                '3': (3.1875, .635), '4': (3.1875, -.635)}
    if (len(pads) != 4 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.625, .6] for p in pads)):
        raise ValueError('LTV-217 requires the reviewed SOP-4 master')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'size')[2] = sx.Atom('0.8')
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -4.25 -1.7) (end 4.25 1.7) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def liteon_ltv817s_lands(master):
    """SMD lands compatible with LTV-817S lead tolerances and body envelope."""
    result = vishay_sfh6106_lands(master)
    rects = [x for x in sx.children(result, 'fp_rect') if sx.value(x, 'layer') == 'F.CrtYd']
    if len(rects) != 1:
        raise ValueError('LTV-817S requires the reviewed SMD courtyard')
    sx.child(rects[0], 'start')[2] = sx.Atom('-2.8')
    sx.child(rects[0], 'end')[2] = sx.Atom('2.8')
    return result


def toshiba_mfsop6_courtyard(master):
    """Retain the reviewed 11-4C1 lands and enclose maximum body and leads."""
    pads = sx.children(master, 'pad')
    expected = {'1': (-3.15, -1.27), '3': (-3.15, 1.27),
                '4': (3.15, 1.27), '6': (3.15, -1.27)}
    if (len(pads) != 4 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.2, .8] for p in pads)):
        raise ValueError('Toshiba MFSOP6 requires the reviewed 11-4C1 master')
    result = copy.deepcopy(master)
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -4 -2.15) (end 4 2.15) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def fairchild_fod817_smd_lands(master):
    """FOD817 surface-mount recommended lands and maximum-lead courtyard."""
    pads = sx.children(master, 'pad')
    expected = {'1': (-4.765, -1.27), '2': (-4.765, 1.27),
                '3': (4.765, 1.27), '4': (4.765, -1.27)}
    if (len(pads) != 4 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.5, 1.78] for p in pads)):
        raise ValueError('FOD817 SMD requires the reviewed SMDIP-4 master')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-4.5' if int(str(pad[1])) <= 2 else '4.5')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.3'), sx.Atom('1.5')]
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -5.5 -2.8) (end 5.5 2.8) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def broadcom_hcpl_so8_lands(master):
    """Broadcom SO-8 recommended lands and maximum-body courtyard."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-2.475, round(-1.905 + (n - 1) * 1.27, 3)) for n in range(1, 5)}
    expected.update({str(n): (2.475, round(1.905 - (n - 5) * 1.27, 3)) for n in range(5, 9)})
    if (len(pads) != 8 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.95, .6] for p in pads)):
        raise ValueError('Broadcom HCPL SO-8 requires the reviewed SOIC-8 master')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-2.795' if int(str(pad[1])) <= 4 else '2.795')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.9'), sx.Atom('0.64')]
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -4 -3) (end 4 3) (stroke (width 0.05) (type solid)) '
                           '(fill none) (layer "F.CrtYd"))'))
    return result


def ti_dbq16_courtyard(master):
    """Keep the compatible SSOP lands and cover TI DBQ0016A's full envelope."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-2.625, round(-2.2225 + (n - 1) * .635, 4)) for n in range(1, 9)}
    expected.update({str(n): (2.625, round(2.2225 - (n - 9) * .635, 4)) for n in range(9, 17)})
    if (len(pads) != 16
            or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.65, .4]
                   for p in pads)):
        raise ValueError('TI DBQ16 courtyard requires the reviewed SSOP-16 pad geometry')
    courtyard = [item for item in master if isinstance(item, list)
                 and sx.value(item, 'layer') == 'F.CrtYd']
    if (len(courtyard) != 12 or any(sx.tag(item) != 'fp_line' for item in courtyard)):
        raise ValueError('TI DBQ16 courtyard requires the reviewed stepped outline')
    result = copy.deepcopy(master)
    result[:] = [item for item in result if not (isinstance(item, list)
                 and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -3.7 -2.91) (end 3.7 2.91) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def ti_cb3q3257_fields(symbol):
    """Keep the control unit and switch units clear of long OOMP field text."""
    for name, y in (('Reference', '16.51'), ('Value', '-16.51')):
        prop, = [p for p in sx.children(symbol, 'property') if p[1] == name]
        sx.child(prop, 'at')[1:4] = [sx.Atom('0'), sx.Atom(y), sx.Atom('0')]


def atmel_tqfp_courtyard(master, count):
    """Enclose the specified TQFP body including permitted mould protrusion."""
    if count not in (44, 64):
        raise ValueError('Unsupported Atmel TQFP package')
    per_side = count // 4
    outer = 5.6625 if count == 44 else 7.6625
    span = (per_side - 1) * .4
    expected = {}
    for j in range(per_side):
        along = round(-span + .8 * j, 4)
        expected[str(j + 1)] = (-outer, along)
        expected[str(per_side + j + 1)] = (along, outer)
        expected[str(2 * per_side + j + 1)] = (outer, -along)
        expected[str(3 * per_side + j + 1)] = (-along, -outer)
    pads = sx.children(master, 'pad')
    if (len(pads) != count
            or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or sorted(map(float, sx.child(p, 'size')[1:3])) != [.55, 1.475]
                   for p in pads)):
        raise ValueError('Atmel TQFP courtyard requires the reviewed pad geometry')
    courtyard = [x for x in master if isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd']
    old = 5.25 if count == 44 else 7.25
    if (len(courtyard) != 20 or any(sx.tag(x) != 'fp_line' for x in courtyard)
            or sum(abs(float(v)) == old for x in courtyard for end in ('start', 'end')
                   for v in sx.child(x, end)[1:3]) != 32):
        raise ValueError('Atmel TQFP courtyard requires the reviewed stepped outline')
    result = copy.deepcopy(master)
    for item in result:
        if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd':
            for end in ('start', 'end'):
                point = sx.child(item, end)
                for axis in (1, 2):
                    value = float(point[axis])
                    if abs(value) == old:
                        point[axis] = sx.Atom(str((old + .30) * (1 if value > 0 else -1)))
    return result


def ti_d8_courtyard(master):
    """Keep the official SOIC-8 lands and cover TI D0008A's maximum envelope."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-2.475, round(-1.905 + (n - 1) * 1.27, 3)) for n in range(1, 5)}
    expected.update({str(n): (2.475, round(1.905 - (n - 5) * 1.27, 3)) for n in range(5, 9)})
    if (len(pads) != 8 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.95, 0.6]
                   for p in pads)):
        raise ValueError('TI D8 courtyard requires the reviewed SOIC-8 pad geometry')
    courtyard = [item for item in master if isinstance(item, list)
                 and sx.value(item, 'layer') == 'F.CrtYd']
    if (len(courtyard) != 12 or any(sx.tag(item) != 'fp_line' for item in courtyard)
            or any(abs(float(sx.child(item, end)[1])) > 3.7
                   or abs(float(sx.child(item, end)[2])) > 2.9
                   for item in courtyard for end in ('start', 'end'))):
        raise ValueError('TI D8 courtyard requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    result[:] = [item for item in result if not (isinstance(item, list)
                 and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -3.7 -2.9) (end 3.7 2.9) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def ti_lp0003a_straight_land_pattern(master):
    """Apply TI's straight-lead LP0003A lands and maximum body envelope."""
    pads = sx.children(master, 'pad')
    actual = {str(p[1]): (tuple(map(float, sx.child(p, 'at')[1:3])), str(p[2]), str(p[3]),
                           tuple(map(float, sx.child(p, 'size')[1:3])), float(sx.child(p, 'drill')[1]))
              for p in pads}
    expected = {str(n): ((1.27 * (n - 1), 0.), 'thru_hole', 'rect' if n == 1 else 'oval',
                         (1.05, 1.5), .75) for n in (1, 2, 3)}
    courtyard = [x for x in master if isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd']
    if len(pads) != 3 or actual != expected or len(courtyard) != 4 or any(sx.tag(x) != 'fp_line' for x in courtyard):
        raise ValueError('TI LP0003A requires the reviewed inline TO-92 master')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'size')[1] = sx.Atom('1.07')
        sx.child(pad, 'drill')[1] = sx.Atom('0.85')
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -1.6 -2.95) (end 4.15 2.45) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def bourns_tc33x_courtyard(master):
    """Keep Bourns' recommended TC33X lands and cover its toleranced body."""
    pads = sx.children(master, 'pad')
    actual = {str(p[1]): (tuple(map(float, sx.child(p, 'at')[1:3])),
                           tuple(map(float, sx.child(p, 'size')[1:3]))) for p in pads}
    expected = {'1': ((-1.8, -1.), (1.2, 1.2)),
                '2': ((1.45, 0.), (1.5, 1.6)), '3': ((-1.8, 1.), (1.2, 1.2))}
    courtyard = [x for x in master if isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd']
    if len(pads) != 3 or actual != expected or any(p[2] != 'smd' for p in pads) or len(courtyard) != 4:
        raise ValueError('TC33X requires the reviewed Bourns master pads and courtyard')
    result = copy.deepcopy(master)
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -2.65 -1.9) (end 2.45 1.9) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def microchip_mcp1700_tt_land_pattern(master):
    """Apply Microchip C04-2104A lands and C04-104B maximum envelope."""
    pads = sx.children(master, 'pad')
    expected = {'1': (-.9375, -.95), '2': (-.9375, .95), '3': (.9375, 0.)}
    if (len(pads) != 3 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.475, .6] for p in pads)):
        raise ValueError('MCP1700 TT requires the reviewed SOT-23 master pads')
    courtyard = [x for x in master if isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd']
    if len(courtyard) != 16 or any(sx.tag(x) != 'fp_line' for x in courtyard):
        raise ValueError('MCP1700 TT requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-1.15' if str(pad[1]) in ('1', '2') else '1.15')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.05'), sx.Atom('0.65')]
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -1.95 -2.05) (end 1.95 2.05) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def ti_dbv0005a_tps613222a_land_pattern(master):
    """Apply TI DBV0005A example lands and maximum body/protrusion envelope."""
    pads = sx.children(master, 'pad')
    expected = {'1': (-1.1375, -.95), '2': (-1.1375, 0.), '3': (-1.1375, .95),
                '4': (1.1375, .95), '5': (1.1375, -.95)}
    if (len(pads) != 5 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.325, .6] for p in pads)):
        raise ValueError('TI DBV0005A requires the reviewed SOT-23-5 master pads')
    courtyard = [x for x in master if isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd']
    if not courtyard or any(sx.tag(x) != 'fp_line' for x in courtyard):
        raise ValueError('TI DBV0005A requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-1.3' if str(pad[1]) in ('1', '2', '3') else '1.3')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.1'), sx.Atom('0.6')]
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -2.1 -2.05) (end 2.1 2.05) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def richtek_rt9742_land_pattern(master):
    """Cover Richtek TSOT-23-5 lead and pitch tolerances with compatible lands."""
    pads = sx.children(master, 'pad')
    expected = {'1': (-1.1375, -0.95), '2': (-1.1375, 0.), '3': (-1.1375, 0.95),
                '4': (1.1375, 0.95), '5': (1.1375, -0.95)}
    if (len(pads) != 5 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.325, 0.6] for p in pads)):
        raise ValueError('RT9742 requires the reviewed SOT-23-5 master pads')
    courtyard = [x for x in master if isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd']
    if not courtyard or any(sx.tag(x) != 'fp_line' for x in courtyard):
        raise ValueError('RT9742 requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'size')[2] = sx.Atom('0.8')
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -2.05 -1.8) (end 2.05 1.8) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def diodes_ap2127_land_pattern(master):
    """Use AP2127 DS36478's SOT-23-5 suggested copper and body envelope."""
    pads = sx.children(master, 'pad')
    expected = {'1': (-1.1375, -0.95), '2': (-1.1375, 0.), '3': (-1.1375, 0.95),
                '4': (1.1375, 0.95), '5': (1.1375, -0.95)}
    if (len(pads) != 5 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.325, 0.6] for p in pads)):
        raise ValueError('AP2127 requires the reviewed SOT-23-5 master pads')
    courtyard = [x for x in master if isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd']
    if not courtyard or any(sx.tag(x) != 'fp_line' for x in courtyard):
        raise ValueError('AP2127 requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-1.3' if str(pad[1]) in ('1', '2', '3') else '1.3')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1'), sx.Atom('0.7')]
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -2.05 -1.8) (end 2.05 1.8) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def everlight_photo_tht_land_pattern(master, size):
    """Size holes for maximum leads and enlarge courtyard for the flange."""
    pads = sx.children(master, 'pad')
    # The reviewed pin remap puts flat-side collector pad 2 at the origin.
    actual = {str(p[1]): (tuple(map(float, sx.child(p, 'at')[1:3])), p[2],
                           tuple(map(float, sx.child(p, 'size')[1:3])), float(sx.child(p, 'drill')[1]))
              for p in pads}
    expected = {'2': ((0., 0.), 'thru_hole', (1.8, 1.8), .9),
                '1': ((2.54, 0.), 'thru_hole', (1.8, 1.8), .9)}
    if size not in ('3mm', '5mm') or len(pads) != 2 or actual != expected:
        raise ValueError('Everlight phototransistor requires reviewed remapped LED master pads')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        pad[3] = sx.Atom('rect' if str(pad[1]) == '1' else 'circle')
        sx.child(pad, 'size')[1:3] = [sx.Atom('2'), sx.Atom('2')]
        sx.child(pad, 'drill')[1] = sx.Atom('1.5')
    courtyard = [item for item in result if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd']
    if len(courtyard) != 1 or sx.tag(courtyard[0]) != 'fp_rect':
        raise ValueError('Everlight phototransistor requires reviewed rectangular courtyard')
    start, end = ((-1.25, -2.35), (3.79, 2.35)) if size == '3mm' else ((-2.08, -3.35), (4.62, 3.35))
    sx.child(courtyard[0], 'start')[1:3] = [sx.Atom(str(x)) for x in start]
    sx.child(courtyard[0], 'end')[1:3] = [sx.Atom(str(x)) for x in end]
    return result


def infineon_ms012aa_courtyard(master):
    """Cover both IR MS-012AA maximum body and conservatively interpreted flash."""
    result = ti_d8_courtyard(master)
    rect, = [item for item in sx.children(result, 'fp_rect') if sx.value(item, 'layer') == 'F.CrtYd']
    sx.child(rect, 'start')[2] = sx.Atom('-3.0')
    sx.child(rect, 'end')[2] = sx.Atom('3.0')
    return result




def infineon_ms012aa_recommended_lands(master):
    """IR MS-012AA 1.78 x 0.72 mm lands, 6.46 mm overall span."""
    result = infineon_ms012aa_courtyard(master)
    for pad in sx.children(result, 'pad'):
        at = sx.child(pad, 'at')
        at[1] = sx.Atom('-2.34' if float(at[1]) < 0 else '2.34')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.78'), sx.Atom('0.72')]
    return result


def ti_dl48_courtyard(master):
    """Keep stock SSOP copper and clear TI 4040048-3/F including flash."""
    pads = sx.children(master, 'pad')
    expected = {n: (-4.7, round((n - 12.5) * .635, 4)) for n in range(1, 25)}
    expected.update({n: (4.7, round((36.5 - n) * .635, 4)) for n in range(25, 49)})
    if (len(pads) != 48 or {int(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.2, .4]
                   or set(sx.child(p, 'layers')[1:]) != {'F.Cu', 'F.Paste', 'F.Mask'} for p in pads)):
        raise ValueError('TI DL48 requires the reviewed SSOP48 master pads')
    result = copy.deepcopy(master)
    result[:] = [item for item in result if not (isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -5.6 -8.4) (end 5.6 8.4) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def ti_dgg48_example_lands(master):
    """Apply TI DGG0048A example lands and enclose maximum body plus flash."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-3.7125, -5.75 + (n - 1) * .5) for n in range(1, 25)}
    expected.update({str(n): (3.7125, 5.75 - (n - 25) * .5) for n in range(25, 49)})
    if (len(pads) != 48 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.475, .3] for p in pads)):
        raise ValueError('TI DGG48 requires the reviewed TSSOP48 master pads')
    courtyard = [item for item in master if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd']
    if len(courtyard) != 12 or any(sx.tag(item) != 'fp_line' for item in courtyard):
        raise ValueError('TI DGG48 requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-3.75' if int(pad[1]) <= 24 else '3.75')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.5'), sx.Atom('0.3')]
    result[:] = [item for item in result if not (isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -4.75 -6.7) (end 4.75 6.7) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def onsemi_case1201_lands(master):
    """Apply case 1201-01 recommended lands and conservative courtyard."""
    result = ti_dgg48_example_lands(master)  # also validates the entire master
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-3.725' if int(pad[1]) <= 24 else '3.725')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.0'), sx.Atom('0.32')]
    rect, = [item for item in sx.children(result, 'fp_rect') if sx.value(item, 'layer') == 'F.CrtYd']
    sx.child(rect, 'start')[1:3] = [sx.Atom('-4.5'), sx.Atom('-6.8')]
    sx.child(rect, 'end')[1:3] = [sx.Atom('4.5'), sx.Atom('6.8')]
    return result


def microchip_at93c86a_sn_lands(master):
    """Microchip C04-2057-SN Rev E, with 0.275 mm toe-to-courtyard clearance."""
    result = ti_d8_courtyard(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-2.7' if int(pad[1]) <= 4 else '2.7')
        sx.child(pad, 'size')[1] = sx.Atom('1.55')
    court, = [rect for rect in sx.children(result, 'fp_rect') if sx.value(rect, 'layer') == 'F.CrtYd']
    sx.child(court, 'start')[1] = sx.Atom('-3.75')
    sx.child(court, 'end')[1] = sx.Atom('3.75')
    return result


def microchip_tc7660_oa_lands(master):
    """Retain compatible SOIC8 length, widen pads and enclose OA geometry."""
    pads = sx.children(master, 'pad')
    expected = {str(n):(-2.475, round(-1.905 + (n-1)*1.27,3)) for n in range(1,5)}
    expected.update({str(n):(2.475, round(1.905 - (n-5)*1.27,3)) for n in range(5,9)})
    if (len(pads) != 8 or {str(p[1]):tuple(map(float,sx.child(p,'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float,sx.child(p,'size')[1:3])) != [1.95,.6] for p in pads)):
        raise ValueError('Microchip OA requires the reviewed SOIC8 master pads')
    courtyard = [x for x in master if isinstance(x,list) and sx.value(x,'layer') == 'F.CrtYd']
    if len(courtyard) != 12 or any(sx.tag(x) != 'fp_line' for x in courtyard):
        raise ValueError('Microchip OA requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result,'pad'):
        sx.child(pad,'size')[2] = sx.Atom('0.8')
    result[:] = [x for x in result if not (isinstance(x,list) and sx.value(x,'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -3.75 -2.95) (end 3.75 2.95) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def microchip_soic14_sl_lands(master):
    """Use Microchip C04-2065-SL lands and enclose maximum TU body."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-2.475, round(-3.81 + (n - 1) * 1.27, 3)) for n in range(1, 8)}
    expected.update({str(n): (2.475, round(3.81 - (n - 8) * 1.27, 3)) for n in range(8, 15)})
    if (len(pads) != 14 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.95, .6] for p in pads)):
        raise ValueError('Microchip SOIC14 requires the reviewed master pads')
    courtyard = [item for item in master if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd']
    if len(courtyard) != 12 or any(sx.tag(item) != 'fp_line' for item in courtyard):
        raise ValueError('Microchip SOIC14 requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-2.7' if int(pad[1]) <= 7 else '2.7')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.55'), sx.Atom('0.6')]
    result[:] = [item for item in result if not (isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -3.75 -4.8) (end 3.75 4.8) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def ti_pw16_example_lands(master):
    """Apply TI PW0016A example lands and maximum-body courtyard."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-2.8625, round(-2.275 + (n - 1) * .65, 3)) for n in range(1, 9)}
    expected.update({str(n): (2.8625, round(2.275 - (n - 9) * .65, 3)) for n in range(9, 17)})
    if (len(pads) != 16 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.475, .4] for p in pads)):
        raise ValueError('TI PW0016A requires the reviewed TSSOP16 master pads')
    courtyard = [item for item in master if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd']
    if len(courtyard) != 12 or any(sx.tag(item) != 'fp_line' for item in courtyard):
        raise ValueError('TI PW0016A requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-2.9' if int(pad[1]) <= 8 else '2.9')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.5'), sx.Atom('0.45')]
    result[:] = [item for item in result if not (isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -3.9 -3) (end 3.9 3) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def onsemi_948aq_compatible_lands(master):
    """Use the compatible historical MTC20 lands and enclose case 948AQ."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-2.8625, round(-2.925 + (n - 1) * .65, 3)) for n in range(1, 11)}
    expected.update({str(n): (2.8625, round(2.925 - (n - 11) * .65, 3)) for n in range(11, 21)})
    if (len(pads) != 20 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.475, .4] for p in pads)):
        raise ValueError('onsemi 948AQ requires the reviewed TSSOP20 master pads')
    courtyard = [item for item in master if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd']
    if len(courtyard) != 12 or any(sx.tag(item) != 'fp_line' for item in courtyard):
        raise ValueError('onsemi 948AQ requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-2.97' if int(pad[1]) <= 10 else '2.97')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.78'), sx.Atom('0.42')]
    result[:] = [item for item in result if not (isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -4.15 -3.75) (end 4.15 3.75) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def exar_ssop20_recommended_lands(master):
    """Use Exar's SSOP20 recommended copper and maximum-body courtyard."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-3.5, round(-2.925 + (n - 1) * .65, 3)) for n in range(1, 11)}
    expected.update({str(n): (3.5, round(2.925 - (n - 11) * .65, 3)) for n in range(11, 21)})
    if (len(pads) != 20 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.9, .4] for p in pads)):
        raise ValueError('Exar SSOP20 requires the reviewed SSOP20 master pads')
    courtyard = [item for item in master if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd']
    if not courtyard or any(sx.tag(item) != 'fp_line' for item in courtyard):
        raise ValueError('Exar SSOP20 requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-3.275' if int(pad[1]) <= 10 else '3.275')
        sx.child(pad, 'size')[1:3] = [sx.Atom('2.25'), sx.Atom('0.43')]
    result[:] = [item for item in result if not (isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -4.65 -4) (end 4.65 4) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def adi_rs28_compatible_lands(master):
    """Apply compatible SSOP lands and enclose the ADI RS-28 maximum body."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-3.5, round(-4.225 + (n - 1) * .65, 3)) for n in range(1, 15)}
    expected.update({str(n): (3.5, round(4.225 - (n - 15) * .65, 3)) for n in range(15, 29)})
    if (len(pads) != 28 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.9, .4] for p in pads)):
        raise ValueError('ADI RS-28 requires the reviewed SSOP28 master pads')
    courtyard = [item for item in master if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd']
    if not courtyard or any(sx.tag(item) != 'fp_line' for item in courtyard):
        raise ValueError('ADI RS-28 requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-3.275' if int(pad[1]) <= 14 else '3.275')
        sx.child(pad, 'size')[1:3] = [sx.Atom('2.25'), sx.Atom('0.43')]
    result[:] = [item for item in result if not (isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -4.65 -5.5) (end 4.65 5.5) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def nxp_sot136_courtyard(master):
    """Retain verified SO28 pads and enclose SOT136-1 body and flash."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-4.65, round(-8.255 + (n - 1) * 1.27, 3)) for n in range(1, 15)}
    expected.update({str(n): (4.65, round(8.255 - (n - 15) * 1.27, 3)) for n in range(15, 29)})
    if (len(pads) != 28 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [2.05, .6] for p in pads)):
        raise ValueError('SOT136 requires the reviewed SOIC-28W pad geometry')
    courtyard = [item for item in master if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd']
    if len(courtyard) != 12 or any(sx.tag(item) != 'fp_line' for item in courtyard):
        raise ValueError('SOT136 requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    result[:] = [item for item in result if not (isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -5.95 -9.5) (end 5.95 9.5) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def nexperia_sot109_courtyard(master):
    """Enclose SOT109-1 maximum body, end protrusions and retained SOIC-16 lands."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-2.475, round(-4.445 + (n - 1) * 1.27, 3)) for n in range(1, 9)}
    expected.update({str(n): (2.475, round(4.445 - (n - 9) * 1.27, 3)) for n in range(9, 17)})
    if (len(pads) != 16 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.95, .6] for p in pads)):
        raise ValueError('SOT109 requires the reviewed SOIC-16 pad geometry')
    courtyard = [item for item in master if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd']
    if (len(courtyard) != 12 or any(sx.tag(item) != 'fp_line' for item in courtyard)
            or any(abs(float(sx.child(item, end)[1])) > 3.7 or abs(float(sx.child(item, end)[2])) > 5.4
                   for item in courtyard for end in ('start', 'end'))):
        raise ValueError('SOT109 requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    result[:] = [item for item in result if not (isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -3.7 -5.4) (end 3.7 5.4) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def ti_pw20_example_lands(master):
    """Use TI PW0020A example lands and maximum body plus flash courtyard."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-2.8625, round(-2.925 + (n - 1) * .65, 3)) for n in range(1, 11)}
    expected.update({str(n): (2.8625, round(2.925 - (n - 11) * .65, 3)) for n in range(11, 21)})
    if (len(pads) != 20 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.475, .4] for p in pads)):
        raise ValueError('TI PW20 requires the reviewed TSSOP-20 pad geometry')
    courtyard = [x for x in master if isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd']
    if len(courtyard) != 12 or any(sx.tag(x) != 'fp_line' for x in courtyard):
        raise ValueError('TI PW20 requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-2.9' if int(str(pad[1])) <= 10 else '2.9')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.5'), sx.Atom('0.45')]
    result[:] = [x for x in result if not (isinstance(x, list) and sx.value(x, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -3.9 -3.7) (end 3.9 3.7) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def ti_pw24_example_lands(master):
    """Use TI PW0024A example lands and maximum-body courtyard."""
    result = ti_pw24_courtyard(master)
    for pad in sx.children(result, 'pad'):
        sx.child(pad, 'at')[1] = sx.Atom('-2.9' if int(str(pad[1])) <= 12 else '2.9')
        sx.child(pad, 'size')[1:3] = [sx.Atom('1.5'), sx.Atom('0.45')]
    rect, = [x for x in sx.children(result, 'fp_rect') if sx.value(x, 'layer') == 'F.CrtYd']
    sx.child(rect, 'start')[1] = sx.Atom('-3.9')
    sx.child(rect, 'end')[1] = sx.Atom('3.9')
    return result


def ti_pw24_courtyard(master):
    """Retain TSSOP-24 lands and enclose TI PW0024A maximum body and flash."""
    pads = sx.children(master, 'pad')
    expected = {str(n): (-2.8625, round(-3.575 + (n - 1) * .65, 3)) for n in range(1, 13)}
    expected.update({str(n): (2.8625, round(3.575 - (n - 13) * .65, 3)) for n in range(13, 25)})
    if (len(pads) != 24 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.475, .4] for p in pads)):
        raise ValueError('TI PW24 requires the reviewed TSSOP-24 pad geometry')
    courtyard = [item for item in master if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd']
    if (len(courtyard) != 12 or any(sx.tag(item) != 'fp_line' for item in courtyard)
            or any(abs(float(sx.child(item, end)[1])) > 3.85 or abs(float(sx.child(item, end)[2])) > 4.35
                   for item in courtyard for end in ('start', 'end'))):
        raise ValueError('TI PW24 requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    result[:] = [item for item in result if not (isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd')]
    result.append(sx.parse('(fp_rect (start -3.85 -4.35) (end 3.85 4.35) '
                           '(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))'))
    return result


def diodes_bcm857bs_land_pattern(master):
    """Diodes BCM857BS DS37299 p. 4 suggested lands, retaining the SOT-363 artwork."""
    pads = sx.children(master, 'pad')
    expected = {'1': (-.8375, -.65), '2': (-.8375, 0), '3': (-.8375, .65),
                '4': (.8375, .65), '5': (.8375, 0), '6': (.8375, -.65)}
    if (len(pads) != 6 or {str(p[1]): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pads} != expected
            or any(p[2] != 'smd' or list(map(float, sx.child(p, 'size')[1:3])) != [1.025, .35]
                   for p in pads)):
        raise ValueError('BCM857BS requires the reviewed SOT-363 pad geometry')
    courtyard = [item for item in master if isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd']
    if len(courtyard) != 12 or any(sx.tag(item) != 'fp_line' for item in courtyard):
        raise ValueError('BCM857BS requires the reviewed stepped courtyard')
    result = copy.deepcopy(master)
    result[:] = [item for item in result if not (isinstance(item, list) and sx.value(item, 'layer') == 'F.CrtYd')]
    for pad in sx.children(result, 'pad'):
        at, size = sx.child(pad, 'at'), sx.child(pad, 'size')
        at[1] = sx.Atom('-.95' if float(at[1]) < 0 else '.95')
        size[1:3] = [sx.Atom('.6'), sx.Atom('.42')]
        pad[3] = sx.Atom('rect')
        pad[:] = [item for item in pad if not (isinstance(item, list) and sx.tag(item) == 'roundrect_rratio')]
    result.append(sx.parse('(fp_rect (start -1.5 -1.35) (end 1.5 1.35) '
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
DUAL_VARIANT_PATTERNS = ('te_1776275_2', KF235_PATTERN, KENTO_PATTERN, 'broadcom_hcpl_so8', *reviewed_tht.EVIDENCE)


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
        if library == cad_custom.LIB:
            return cad_custom.footprint_path(entry)
        path = self.library_root / 'footprints' / f'{library}.pretty' / f'{entry}.kicad_mod'
        if library == HOLE_LIBRARY:
            key = 'mechanical_mounting_hole_' + entry
            if decisions().get(key, {}).get('decision') != 'mounting_hole':
                return None
            path = ROOT / 'source_file/kicad_library' / f'{library}.pretty' / f'{entry}.kicad_mod'
        return path if path.is_file() else None

    def symbol(self, library_id, trail=None):
        if not isinstance(library_id, str) or ':' not in library_id:
            raise KeyError(library_id)
        library, entry = library_id.split(':', 1)
        if any(char in library + entry for char in ['/','\\']) or '..' in library + entry:
            raise KeyError(library_id)
        if library == cad_custom.LIB:
            return cad_custom.symbol(cad_custom.recipe(entry))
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
    mode = decision_for(part).get('decision')
    if mode == 'recheck':
        return dict.fromkeys(KINDS, '') | {'allow_project_fallback': False}, [
            'Awaiting re-ingestion. Default artwork accepted. Verify identity, pinout, lands and fit.']
    if mode in ('partial_approved', 'not_applicable'):
        return selections, []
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
    if (selections.get('machine_solder') and not selections.get('hand_solder')
            and not part.get('zcode_part_source') and not part.get('kicad_no_auto_hand_solder')):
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


def non_pcb_item(part, key):
    row = decision_for(part)
    if row.get('decision') == 'not_applicable':
        return row['id'] == key and part['kicad'].get('reason') == row['reason']
    return part.get('taxonomy_2') == 'connector' and (
        part.get('taxonomy_5') in ('crimp', 'housing') or
        (part.get('taxonomy_5') == 'panel_mount' and part.get('component_role') == 'panel_mount_socket') or
        part.get('taxonomy_3') == 'header_oobb')


def cad_exempt(part, key):
    row = decision_for(part)
    if row.get('decision') == 'cad_optional':
        return (key == row['id'] and part.get('taxonomy_2') == 'heatsink'
                and part.get('pcb_mountable') is True and part['kicad'].get('reason') == row['reason'])
    return part.get('pcb_mountable') is False and non_pcb_item(part, key)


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
            return (cad_exempt(part, Path(directory).name) and
                    isinstance(selection.get('reason'), str) and bool(selection['reason'].strip()) and
                    not any(selection.get(k) for k in ('symbol', 'machine_solder', 'hand_solder')) and
                    manifest.get('status') == 'not_applicable' and not manifest.get('assets')
                    and manifest.get('reason') == selection.get('reason')
                    and not any(output.rglob('*.kicad_sym')) and not any(output.rglob('*.kicad_mod')))
        row = decision_for(part)
        partial = row.get('decision') == 'partial_approved'
        if partial and (row['id'] != Path(directory).name or
                        not partial_matches(row, manifest['assets']) or
                        any(selection.get(k) != row[k] for k in KINDS)):
            return False
        if (partial and row.get('symbol') and row.get('machine_solder') and
                manifest.get('issues') != [
                    'Assets approved independently; the combined CAD set is not approved. ' + row['reason']]):
            return False
        if manifest.get('status') != ('partial_approved' if partial else 'complete'):
            return False
        masters = masters or Masters()
        candidates = candidates if candidates is not None else project_candidates(Path(directory).parent)
        selections, _ = select_sources(copy.deepcopy(part), masters, candidates.get(Path(directory).name, {}))
        check_kf235_selection(Path(directory).name, part, selections)
        check_kento_selection(Path(directory).name, part, selections)
        cad_custom.check(Path(directory).name, selections, masters)
        reviewed_tht.check_stock_dip(part, selections)
        assets = {a['kind']: a for a in manifest['assets']}
        expected = ['symbol', 'machine_solder'] + (['hand_solder'] if selections.get('hand_solder') else [])
        if partial:
            expected = [kind for kind in KINDS if row[kind]]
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
    row = decision_for(part)
    if row and row['id'] != part_id:
        raise ValueError(f'{part_id}: CAD decision does not match directory')
    if part.get('kicad', {}).get('applicability') == 'not_applicable':
        selection = part['kicad']
        reason = selection.get('reason')
        if not cad_exempt(part, part_id) or not isinstance(reason, str) or not reason.strip():
            raise ValueError('KiCad not_applicable requires a non-PCB item or explicit mechanical exemption and reason.')
        if any(selection.get(key) for key in ('symbol', 'machine_solder', 'hand_solder')):
            raise ValueError('A non-PCB connector cannot also select PCB library assets.')
        output = directory / 'data/kicad'
        previous = output / 'manifest.json'
        if previous.is_file() and json.loads(previous.read_text(encoding='utf-8')).get('assets'):
            raise ValueError('Existing KiCad assets require review before changing applicability.')
        if output.exists() and (any(output.rglob('*.kicad_sym')) or any(output.rglob('*.kicad_mod'))):
            raise ValueError('Existing KiCad assets require review before changing applicability.')
        for variant in ('machine_solder', 'hand_solder'):
            placeholder = output / variant / 'README.md'
            if placeholder.is_file() and 'No verified official master is available.' in placeholder.read_text(encoding='utf-8'):
                retire_obsolete(output, [f'{variant}/README.md'], [])
        manifest = {'format_version': 1, 'oomp_id': part_id, 'status': 'not_applicable',
                    'assets': [], 'issues': [], 'reason': selection['reason']}
        write_report(output / 'manifest', manifest)
        message = ('No CAD assets are supplied.' if row.get('decision') == 'cad_optional'
                   else 'This item has no PCB solder pads.')
        write_changed(output / 'README.md', '# KiCad applicability\n\n' + selection['reason']
                      + '\n\n' + message + ' See the [component record](../../README.md) '
                      'for details.\n')
        return manifest
    if row.get('decision') in ('not_applicable', 'cad_optional'):
        raise ValueError(f'{part_id}: repopulate this CAD-exempt part before building CAD')
    masters = masters or Masters()
    if candidates is None:
        candidates = project_candidates(directory.parent)
    selections, issues = select_sources(part, masters, candidates.get(part_id, {}))
    check_kf235_selection(part_id, part, selections)
    check_kento_selection(part_id, part, selections)
    cad_custom.check(part_id, selections, masters)
    reviewed_tht.check_stock_dip(part, selections)
    output = directory / 'data/kicad'
    old_manifest_path = output / 'manifest.json'
    old_manifest = json.loads(old_manifest_path.read_text()) if old_manifest_path.is_file() else {'assets': []}
    assets = []
    mark = str(part.get('md5_6_alpha_upper', part.get('md5_6_alpha', ''))).upper()
    if not re.fullmatch(r'[A-Z0-9]{1,6}', mark):
        raise ValueError(f'{part_id}: missing existing MD5 alpha identifier')
    symbol_id = selections.get('symbol', '')
    from working_oomp_populate_kicad_reviewed import TI_DL48, verify_ordered_masters
    if symbol_id or selections.get('machine_solder') or selections.get('hand_solder'):
        verify_ordered_masters(part_id, part, selections)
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
        if part_id in LOGICAL_TERMINALS:
            use_logical_terminals(renamed, part_id, row, selections)
        symbol_variant = part.get('kicad_symbol_variant')
        if symbol_variant:
            broadcom_ids = {'electronic_ic_optocoupler_phototransistor_output_optocoupler_soic_8_broadcom_limited_hcpl_0501_500e': ('Isolator:6N135', '0501'),
                            'electronic_ic_optocoupler_phototransistor_output_optocoupler_soic_8_broadcom_limited_hcpl_0600_500e': ('Isolator:HCPL-0600', '0600')}
            tactile_variants = {
                'alps_skrpace010_partial': 'electronic_switch_tactile_surface_mount_alps_alpine_skrpace010',
                'switronic_it1109s_partial': 'electronic_switch_tactile_surface_mount_switronic_it_1109s',
            }
            if (tactile_variants.get(symbol_variant) == part_id
                    and symbol_id == 'Switch:SW_Push'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                tactile_four_terminal_symbol(renamed)
            elif (symbol_variant == 'microchip_atmega328p_mu_partial'
                    and part_id == 'electronic_ic_microcontroller_8_bit_avr_qfn_32_5_mm_x_5_mm_microchip_atmega328p_mu'
                    and symbol_id == 'MCU_Microchip_ATmega:ATmega328P-M'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                pass  # Use the verified official pinout and stacked power pins unchanged.
            elif (symbol_variant == 'jscj_cj78l05_partial'
                    and part_id == 'electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_89_3_jiangsu_changjing_electronics_technology_co_ltd_cj78l05'
                    and symbol_id == 'Regulator_Linear:L78L05_SOT89'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                pass  # Manufacturer's OUT, GND, IN lead numbers match this symbol.
            elif (symbol_variant == 'opsco_sk6812side_a_partial'
                    and part_id == 'electronic_led_4020_side_view_rgb_sk6812_opsco_optoelectronics_sk6812side_a'
                    and symbol_id == 'LED:SK6812'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                pins = {sx.value(pin, 'name'): pin for unit in sx.children(renamed, 'symbol')
                        for pin in sx.children(unit, 'pin')}
                if set(pins) != {'VSS', 'DIN', 'VDD', 'DOUT'}:
                    raise ValueError('Unexpected SK6812 symbol pins')
                for name, number in {'DIN': '1', 'VDD': '2', 'DOUT': '3', 'VSS': '4'}.items():
                    sx.child(pins[name], 'number')[1] = sx.q(number)
                sx.child(pins['VSS'], 'name')[1] = sx.q('GND')
            elif (symbol_variant == 'ti_cc1020_partial'
                    and part_id == 'electronic_ic_rf_sub_ghz_rf_transceiver_qfn_32_ep_texas_instruments_cc1020rssr'
                    and symbol_id == '74xx:74HC595'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                ti_cc1020_symbol(renamed)
            elif (symbol_variant == 'infineon_ir2103_family_partial'
                    and (part_id, symbol_id) in {
                        ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2101strpbf', 'Driver_FET:IR2101'),
                        ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2104strpbf', 'Driver_FET:IR2104'),
                        ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2108strpbf', 'Driver_FET:IR2108'),
                        ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2109strpbf', 'Driver_FET:IR2109'),
                        ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2111spbf', 'Driver_FET:IR2111'),
                        ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2184strpbf', 'Driver_FET:IR2184'),
                        ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2103strpbf', 'Driver_FET:IR2103'),
                        ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_irs2103strpbf', 'Driver_FET:IRS2103')}
                    and not selections.get('hand_solder')
                    and (not selections.get('machine_solder')
                         or ((part_id, symbol_id) in {
                                 ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2101strpbf', 'Driver_FET:IR2101'),
                                 ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2103strpbf', 'Driver_FET:IR2103'),
                                 ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2104strpbf', 'Driver_FET:IR2104'),
                                 ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2108strpbf', 'Driver_FET:IR2108'),
                                 ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2109strpbf', 'Driver_FET:IR2109'),
                                 ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2184strpbf', 'Driver_FET:IR2184'),
                                 ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_irs2103strpbf', 'Driver_FET:IRS2103'),
                                 ('electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2111spbf', 'Driver_FET:IR2111')}
                             and selections.get('machine_solder') == 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'
                             and part.get('kicad_land_pattern') == 'infineon_ms012aa_recommended_lands'))):
                pass  # Verified eight-pin manufacturer's symbol.
            elif (symbol_variant == 'wch_ch343g_partial'
                    and part_id == 'electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch343g'
                    and symbol_id == 'Interface_USB:CH343G'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                pins = {sx.value(pin, 'number'): pin for unit in sx.children(renamed, 'symbol')
                        for pin in sx.children(unit, 'pin')}
                if set(pins) != set(map(str, range(1, 17))):
                    raise ValueError('Unexpected CH343G symbol pins')
                # V3 is an input in the low-voltage mode and output in 5 V mode.
                pins['4'][1] = 'passive'
                # Pin 10 also reads a pull-down at startup to select TNOW mode.
                pins['10'][1] = 'bidirectional'
                sx.child(pins['10'], 'name')[1] = sx.q('~{DTR}/TNOW')
                # Leave room for the longer pin-10 label above the GND label.
                sx.child(pins['1'], 'at')[1] = '-5.08'
            elif (symbol_variant == 'ublox_sam_m8q_partial'
                    and part_id == 'electronic_sensor_gnss_module_u_blox_sam_m8q'
                    and symbol_id == 'RF_GPS:SAM-M8Q'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                for prop in sx.children(renamed, 'property'):
                    if str(prop[1]) in {'Reference', 'Value'}:
                        at = sx.child(prop, 'at')
                        at[1] = '0'
                        at[2] = '19.05' if str(prop[1]) == 'Reference' else '16.51'
            elif (symbol_variant == 'ams_ccs811_partial'
                    and part_id == 'electronic_sensor_air_quality_lga_20_ams_ccs811b_jopr'
                    and symbol_id == 'Sensor_Gas:CCS811'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                ams_ccs811_symbol(renamed)
            elif (symbol_variant == 'vishay_tcrt5000l_partial'
                    and part_id == 'electronic_sensor_tcrt5000_4_pin_vishay_tcrt5000l'
                    and symbol_id == 'Sensor_Proximity:CNY70'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                vishay_tcrt5000l_symbol(renamed)
            elif (symbol_variant == 'corechips_sl21a_partial'
                    and part_id == 'electronic_ic_controller_usb_hub_controller_4_port_sop_16_corechips_sl21a'
                    and symbol_id == '74xx:74HC595'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                corechips_sl21a_symbol(renamed)
            elif (symbol_variant == 'infineon_ir2156_partial'
                    and part_id == 'electronic_ic_driver_cfl_controller_soic_14_infineon_ir2156strpbf'
                    and symbol_id == '74xx:74HC595'
                    and selections.get('machine_solder') == selections.get('hand_solder')
                        == 'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm'):
                infineon_ir2156_symbol(renamed)
            elif (symbol_variant == 'tl431_so8_explicit_anodes'
                    and part_id in {
                        'electronic_ic_power_management_shunt_regulator_soic_8_stmicroelectronics_tl431acdt',
                        'electronic_ic_power_management_shunt_regulator_soic_8_stmicroelectronics_tl431idt',
                        'electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tl431aidr',
                        'electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tl431cdr',
                        'electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tlv431aidr'}
                    and symbol_id == 'Reference_Voltage:TL431D'
                    and selections.get('machine_solder') == selections.get('hand_solder')
                        == 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'):
                tl431_so8_symbol(renamed)
            elif (symbol_variant == 'ti_sn75451b'
                    and symbol_id == '74xx:74LS09'
                    and ((part_id == 'electronic_ic_driver_peripheral_driver_soic_8_texas_instruments_sn75451bdr'
                          and selections.get('machine_solder') == 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'
                          and not selections.get('hand_solder')
                          and part.get('kicad_land_pattern') == 'ti_d8_max_body_courtyard')
                         or (part_id == 'electronic_ic_driver_dual_peripheral_and_gate_driver_dip_8_texas_instruments_sn75451bp'
                             and (not selections.get('machine_solder') and not selections.get('hand_solder')
                                  or selections.get('machine_solder') == selections.get('hand_solder')
                                  == 'Package_DIP:DIP-8_W7.62mm')))):
                ti_sn75451b_symbol(renamed)
            elif (symbol_variant == 'ti_sn75453b'
                    and part_id == 'electronic_ic_driver_dual_peripheral_driver_soic_8_texas_instruments_sn75453bdr'
                    and symbol_id == '74xx:74LS32'
                    and selections.get('machine_solder') == 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'
                    and not selections.get('hand_solder')
                    and part.get('kicad_land_pattern') == 'ti_d8_max_body_courtyard'):
                ti_sn75453b_symbol(renamed)
            elif (symbol_variant == 'infineon_ir2117'
                    and part_id == 'electronic_ic_driver_high_side_gate_driver_soic_8_infineon_ir2117strpbf'
                    and symbol_id == 'Driver_FET:IR2111'
                    and selections.get('machine_solder') == selections.get('hand_solder')
                        == 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'
                    and part.get('kicad_land_pattern') == 'infineon_ms012aa_recommended_lands'):
                infineon_ir2117_symbol(renamed)
            elif (symbol_variant == 'infineon_ir2520d_partial'
                    and part_id == 'electronic_ic_driver_fluorescent_ballast_controller_dip_8_infineon_ir2520dpbf'
                    and symbol_id == 'Driver_FET:IR2153'
                    and ((not selections.get('machine_solder') and not selections.get('hand_solder'))
                         or (selections.get('machine_solder') == selections.get('hand_solder')
                             == 'Package_DIP:DIP-8_W7.62mm'
                             and not part.get('kicad_land_pattern')))):
                infineon_ir2520d_symbol(renamed)
            elif (symbol_variant == 'atmel_at25df321a_partial'
                    and part_id == 'electronic_ic_memory_spi_nor_flash_32_mbit_soic_8_208mil_renesas_at25df321a_sh_t'
                    and symbol_id == 'Memory_Flash:AT25SF081-SSHD-X'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                atmel_at25df321a_symbol(renamed)
            elif (symbol_variant == 'adi_ade7953_partial'
                    and part_id == 'electronic_ic_power_meter_energy_metering_qfn_28_analog_devices_ade7953acpz'
                    and symbol_id == 'Sensor:ADE7953xCP'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                adi_ade7953_symbol(renamed)
            elif (symbol_variant == 'ti_cb3q3257_fields'
                    and part_id == 'electronic_ic_logic_quad_2_channel_fet_multiplexer_ssop_16_4_4mm_texas_instruments_sn74cb3q3257dbqr'
                    and symbol_id == '74xx:74CBTLV3257'
                    and selections.get('machine_solder') == 'Package_SO:SSOP-16_3.9x4.9mm_P0.635mm'):
                ti_cb3q3257_fields(renamed)
            elif (symbol_variant == 'exar_sp706_partial'
                    and part_id == 'electronic_ic_power_management_processor_supervisor_watchdog_soic_8_maxlinear_sp706sen_l_tr'
                    and symbol_id == 'Power_Supervisor:DIO705'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                exar_sp706_symbol(renamed)
            elif (symbol_variant == 'microchip_tc7660'
                    and part_id == 'electronic_ic_power_management_charge_pump_voltage_inverter_soic_8_microchip_tc7660eoa713'
                    and symbol_id == 'Regulator_SwitchedCapacitor:ICL7660'
                    and selections.get('machine_solder') == 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'):
                microchip_tc7660_symbol(renamed)
            elif (symbol_variant == 'microchip_attiny_soic14_vdd'
                    and (part_id, symbol_id) in {
                        ('electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr', 'MCU_Microchip_ATtiny:ATtiny404-SS'),
                        ('electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny1604_ssnr', 'MCU_Microchip_ATtiny:ATtiny1604-SS')}
                    and selections.get('machine_solder') == 'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm'):
                microchip_attiny_soic14_vdd(renamed)
            elif (symbol_variant == 'ti_ads1219_pw' and symbol_id == 'Analog_ADC:ADS1220xPW'
                    and part_id == 'electronic_ic_converter_analog_to_digital_converter_tssop_16_texas_instruments_ads1219ipw'
                    and selections.get('machine_solder') == 'Package_SO:TSSOP-16_4.4x5mm_P0.65mm'):
                ti_ads1219_pw_symbol(renamed)
            elif (symbol_variant == 'ti_sn74lvch16245a' and symbol_id == '74xx:MC74LCX16245DT'
                    and part_id == 'electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_texas_instruments_sn74lvch16245adggr'
                    and selections.get('machine_solder') == 'Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm'):
                ti_sn74lvch16245a_symbol(renamed)
            elif (symbol_variant == 'nexperia_164245' and symbol_id == '74xx:MC74LCX16245DT'
                    and part_id == 'electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_nexperia_74alvc164245dgg_11'
                    and selections.get('machine_solder') == 'Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm'):
                nexperia_164245_symbol(renamed)
            elif (symbol_variant == 'onsemi_lcx16244_partial' and symbol_id == '74xx:MC74LCX16245DT'
                    and part_id == 'electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_onsemi_74lcx16244mtdx'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                onsemi_lcx16244_symbol(renamed)
            elif (symbol_variant == 'onsemi_lcx16374' and symbol_id == '74xx:MC74LCX16245DT'
                    and part_id == 'electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_onsemi_74lcx16374mtdx'
                    and selections.get('machine_solder') == 'Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm'):
                onsemi_lcx16374_symbol(renamed)
            elif (symbol_variant in {'nexperia_sot362_buffer', 'nexperia_sot362_transceiver', 'nexperia_sot362_flipflop'}
                    and symbol_id == '74xx:MC74LCX16245DT'
                    and (symbol_variant, part_id) in {
                        ('nexperia_sot362_buffer', 'electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_nexperia_74lvc16244adgg_118'),
                        ('nexperia_sot362_transceiver', 'electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_nexperia_74lvc162245adgg_11'),
                        ('nexperia_sot362_flipflop', 'electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_nexperia_74lvc16374adgg_118')}
                    and selections.get('machine_solder') == 'Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm'):
                nexperia_sot362_logic_symbol(renamed, symbol_variant.removeprefix('nexperia_sot362_'))
            elif (symbol_variant in {'ti_sn74alvch16374', 'ti_sn74lvth16373'} and symbol_id == '74xx:MC74LCX16245DT'
                    and ((symbol_variant == 'ti_sn74alvch16374' and part_id == 'electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_texas_instruments_sn74alvch16374dggr')
                         or (symbol_variant == 'ti_sn74lvth16373' and part_id == 'electronic_ic_logic_16_bit_d_type_transparent_latch_tri_state_tssop_48_texas_instruments_sn74lvth16373dggr'))
                    and selections.get('machine_solder') == 'Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm'):
                ti_sn74x1637x_symbol(renamed, symbol_variant == 'ti_sn74alvch16374')
            elif part_id in TI_DL48 and symbol_variant == TI_DL48[part_id][2]:
                if symbol_variant == 'ti_sn74x162244':
                    ti_sn74x162244_symbol(renamed)
                else:
                    ti_sn74lvch16245a_symbol(renamed)
            elif (symbol_variant == 'ti_sn74x162244' and symbol_id == '74xx:MC74LCX16245DT'
                    and part_id in {'electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_texas_instruments_sn74abt162244dggr',
                                    'electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_texas_instruments_sn74lvth162244dggr'}
                    and selections.get('machine_solder') == 'Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm'):
                ti_sn74x162244_symbol(renamed)
            elif (symbol_variant == 'exar_sp3223' and symbol_id == '74xx:74HC595'
                    and part_id == 'electronic_ic_interface_rs_232_transceiver_ssop_20_208mil_maxlinear_sp3223eea_l_tr'
                    and selections.get('machine_solder') == 'Package_SO:SSOP-20_5.3x7.2mm_P0.65mm'):
                exar_sp3223_symbol(renamed)
            elif (symbol_variant == 'ti_tps60110_partial'
                    and part_id == 'electronic_ic_power_management_charge_pump_regulated_converter_htssop_20_ep_texas_instruments_tps60110pwpr'
                    and symbol_id == '74xx:74HC595'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                ti_tps60110_symbol(renamed)
            elif (symbol_variant == 'exar_sp3243_partial' and symbol_id == '74xx:74HC595'
                    and part_id == 'electronic_ic_interface_rs_232_transceiver_ssop_28_208mil_maxlinear_sp3243eea_l_tr'
                    and not selections.get('machine_solder') and not selections.get('hand_solder')):
                exar_sp3243_symbol(renamed)
            elif (symbol_variant == 'adi_adm213' and symbol_id == '74xx:74HC595'
                    and part_id == 'electronic_ic_interface_rs_232_transceiver_ssop_28_208mil_analog_devices_adm213earsz_reel'
                    and selections.get('machine_solder') == 'Package_SO:SSOP-28_5.3x10.2mm_P0.65mm'):
                adi_adm213_symbol(renamed)
            elif (symbol_variant == 'nxp_sja1000' and symbol_id == '74xx:74HC595'
                    and part_id == 'electronic_ic_interface_can_controller_soic_28_nxp_semiconductors_sja1000t_n1_118'
                    and selections.get('machine_solder') == 'Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm'):
                nxp_sja1000_symbol(renamed)
            elif (symbol_variant == 'cypress_cy2308' and symbol_id == '74xx:74HC595'
                    and part_id == 'electronic_ic_clock_management_zero_delay_clock_buffer_soic_16_infineon_cypress_semicon_cy2308sxi_1'
                    and selections.get('machine_solder') == 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm'):
                cypress_cy2308_symbol(renamed)
            elif (symbol_variant == 'vishay_sfh6106' and symbol_id == 'Isolator:PC817'
                    and part_id == 'electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_vishay_intertech_sfh6106_1x001t'
                    and selections.get('machine_solder') == 'Package_DIP:SMDIP-4_W9.53mm_Clearance8mm'):
                vishay_sfh6106_symbol(renamed)
            elif (symbol_variant == 'broadcom_hcpl_so8' and part_id in broadcom_ids
                    and symbol_id == broadcom_ids[part_id][0]
                    and selections.get('machine_solder') == 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'):
                broadcom_hcpl_so8_symbol(renamed, broadcom_ids[part_id][1])
            elif symbol_variant == 'nexperia_74hc4066bq_optional_exposed_land' and symbol_id == 'Analog_Switch:CD4066BE':
                footprint_path = masters.footprint_path(selections.get('machine_solder', ''))
                if footprint_path is None or selections['machine_solder'] != 'Package_DFN_QFN:DHVQFN-14-1EP_2.5x3mm_P0.5mm_EP1x1.5mm':
                    raise ValueError('74HC4066 exposed-land symbol requires the reviewed footprint')
                footprint = sx.parse(footprint_path.read_text(encoding='utf-8'))
                if {str(p[1]) for p in sx.children(footprint, 'pad') if str(p[1])} != {str(i) for i in range(1, 16)}:
                    raise ValueError('74HC4066 exposed-land footprint must have pads 1 through 15')
                add_nexperia_4066_exposed_land(renamed)
            elif (symbol_variant == 'nexperia_hef4060_oscillator' and symbol_id == '4xxx:4060'
                  and part_id == 'electronic_ic_logic_14_stage_binary_ripple_counter_oscillator_soic_16_nexperia_hef4060bt_653'
                  and selections.get('machine_solder') == 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm'):
                nexperia_hef4060_symbol(renamed)
            elif (symbol_variant == 'ti_sn74cbt3244_two_enable' and symbol_id == '74xx:74CBTLV3861'
                  and part_id == 'electronic_ic_logic_octal_fet_bus_switch_soic_20_300mil_texas_instruments_sn74cbt3244dwr'
                  and selections.get('machine_solder') == 'Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm'):
                ti_sn74cbt3244_symbol(renamed)
            elif (symbol_variant == 'ti_sn74cbtlv3245a_single_enable' and symbol_id == '74xx:74CBTLV3861'
                  and part_id == 'electronic_ic_logic_octal_fet_bus_switch_tssop_20_texas_instruments_sn74cbtlv3245apwr'
                  and selections.get('machine_solder') == 'Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm'):
                ti_sn74cbtlv3245a_symbol(renamed)
            elif (symbol_variant == 'ti_sn74lvcc4245a_dual_supply' and symbol_id == '74xx:74HC245'
                  and part_id == 'electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_24_texas_instruments_sn74lvcc4245apwr'
                  and selections.get('machine_solder') == 'Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm'):
                ti_sn74lvcc4245a_symbol(renamed)
            elif (symbol_variant == 'nexperia_74lvc4245a_dual_supply' and symbol_id == '74xx:74HC245'
                  and part_id == 'electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_24_nexperia_74lvc4245apw_118'
                  and selections.get('machine_solder') == 'Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm'):
                nexperia_74lvc4245a_symbol(renamed)
            elif (symbol_variant == 'ti_tpic6b595_open_drain' and symbol_id == '74xx:74HC595'
                  and part_id == 'electronic_ic_logic_power_logic_octal_shift_register_driver_soic_20_300mil_texas_instruments_tpic6b595dwr'
                  and selections.get('machine_solder') == 'Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm'):
                ti_tpic6b595_symbol(renamed)
            elif symbol_variant == reviewed_tht.symbol_variant(part_id):
                reviewed_tht.adapt_symbol(renamed, part_id, symbol_variant, symbol_id)
            else:
                raise ValueError('Unsupported KiCad symbol variant or master')
        reviewed_tht.position_logic_fields(renamed, part_id, symbol_id)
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
                # The legacy CCS811 taxonomy says LGA-20 although the exact
                # device has ten terminals and an exposed pad.
                value = {'ams_ccs811_partial': 'CCS811B-JOPR',
                         'ti_cc1020_partial': 'CC1020RSSR',
                         'opsco_sk6812side_a_partial': 'SK6812SIDE-A',
                         'jscj_cj78l05_partial': 'CJ78L05',
                         'wch_ch343g_partial': 'CH343G',
                         'microchip_atmega328p_mu_partial': 'ATmega328P-MU',
                         'ublox_sam_m8q_partial': 'SAM-M8Q',
                         'alps_skrpace010_partial': 'SKRPACE010',
                         'switronic_it1109s_partial': 'IT-1109S'}.get(
                             symbol_variant, part.get('name_readable', part_id))
                if symbol_variant == 'infineon_ir2103_family_partial' or part_id in PROMOTED_SYMBOL_HASHES:
                    value = 'AP7361C-33' if part_id == AP7361C_33 else part['taxonomy_15'].upper()
                if part_id == CH340E:
                    value = 'CH340E'
                if part_id in LOGICAL_TERMINALS:
                    # Keep unresolved case sizes and optical orientation off the schematic.
                    value = {'Device:Battery_Cell': 'Rechargeable cell', 'Device:LED': 'Green LED',
                             'Device:Crystal': 'Crystal (verify order)'}.get(symbol_id, value)
                    if symbol_id == 'Device:LED':
                        sx.child(prop, 'at')[2] = '-5.08'  # clear the emission arrows
                if part_id in SYMBOL_RECIPES and row.get('decision') == 'partial_approved':
                    # Distinguish the LPC and SPI devices even when the legacy
                    # display name is identical. Avoid printing clipped orders.
                    value = SYMBOL_RECIPES[part_id][3]
                prop[2] = sx.q(value)
            if prop[1] == 'Footprint':
                if (row.get('decision') == 'partial_approved' and row.get('symbol')
                        and row.get('machine_solder')):
                    # Each asset is approved separately, but their combined use is not.
                    prop[2] = sx.q('')
                elif masters.footprint_path(selections.get('machine_solder', '')):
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
        if part.get('kicad_land_pattern') == 'mdd_sm4007pl_sod123fl':
            if (part_id != 'electronic_diode_rectifier_sod_123fl_mdd_microdiode_semiconductor_sm4007pl'
                    or source_id != 'Diode_SMD:D_SOD-123F'):
                raise ValueError('MDD land pattern requires the exact reviewed part and master')
            source = mdd_sm4007pl_lands(source)
        if part.get('kicad_land_pattern') == 'hottech_1n5819ws_sod323':
            if (part_id != 'electronic_diode_schottky_sod_323_guangdong_hottech_1n5819ws'
                    or source_id != 'Diode_SMD:D_SOD-323'):
                raise ValueError('Hottech land pattern requires the exact reviewed part and master')
            source = hottech_1n5819ws_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'liteon_ltv217':
            if source_id != 'Package_SO:SOP-4_4.4x2.6mm_P1.27mm':
                raise ValueError('LTV-217 requires the reviewed SOP-4 master')
            source = liteon_ltv217_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'liteon_ltv817s':
            if source_id != 'Package_DIP:SMDIP-4_W9.53mm_Clearance8mm':
                raise ValueError('LTV-817S requires the reviewed SMDIP-4 master')
            source = liteon_ltv817s_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'vishay_sfh6106':
            if source_id != 'Package_DIP:SMDIP-4_W9.53mm_Clearance8mm':
                raise ValueError('SFH6106 requires the reviewed SMDIP-4 master')
            source = vishay_sfh6106_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'toshiba_mfsop6_courtyard':
            if source_id != 'Package_SO:Toshiba_SOIC-4-6_4.4x3.6mm_P1.27mm':
                raise ValueError('Toshiba MFSOP6 requires the reviewed 11-4C1 master')
            source = toshiba_mfsop6_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'fairchild_fod817_smd':
            if source_id != 'Package_DIP:SMDIP-4_W9.53mm_Clearance8mm':
                raise ValueError('FOD817 SMD requires the reviewed SMDIP-4 master')
            source = fairchild_fod817_smd_lands(source)
        if part.get('kicad_land_pattern') == 'broadcom_hcpl_so8':
            if source_id != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm':
                raise ValueError('Broadcom HCPL SO-8 requires the reviewed SOIC-8 master')
            source = broadcom_hcpl_so8_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'kemet_c1006_x5r_1210_ge_22uf':
            source = kemet_1210_high_capacitance_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') in ('kemet_c1006_x5r_0603_density_b', 'kemet_c1003_c0g_0603_density_b'):
            source = kemet_0603_x5r_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') in ('diodes_ds36196_sot23', 'diodes_ds35415_sot23', 'diodes_ds31735_sot23'):
            source = diodes_sot23_ds36196_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'worldsemi_ws2812b_mini_v6':
            source = worldsemi_ws2812b_mini_v6_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_dw24_max_body_courtyard':
            if source_id != 'Package_SO:SOIC-24W_7.5x15.4mm_P1.27mm':
                raise ValueError('TI DW courtyard requires the reviewed SOIC-24W master')
            source = ti_dw24_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_dw20_max_body_courtyard':
            if source_id != 'Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm':
                raise ValueError('TI DW20 courtyard requires the reviewed SOIC-20W master')
            source = ti_dw_courtyard(source, 20)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_dw16_max_body_courtyard':
            if source_id != 'Package_SO:SOIC-16W_7.5x10.3mm_P1.27mm':
                raise ValueError('TI DW16 courtyard requires the reviewed SOIC-16W master')
            source = ti_dw_courtyard(source, 16)
        if (part.get('kicad_land_pattern') == 'ti_d8_max_body_courtyard'
                and (variant == 'machine_solder' or (variant == 'hand_solder' and part_id in {
                    'electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tl431aidr',
                    'electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tl431cdr',
                    'electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tlv431aidr'}))):
            if source_id != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm':
                raise ValueError('TI D8 courtyard requires the reviewed SOIC-8 master')
            source = ti_d8_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_dl48_courtyard':
            if part_id not in TI_DL48:
                raise ValueError('Unreviewed TI DL48 device')
            source = ti_dl48_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'microchip_at93c86a_sn':
            if (part_id != 'electronic_ic_memory_microwire_eeprom_16_kbit_soic_8_microchip_at93c86a_10su_2_7t'
                    or part.get('part_number_manufacturer') != 'AT93C86A-10SU-2.7-T'
                    or selections.get('symbol') != 'Memory_EEPROM:93CxxC'
                    or source_id != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'):
                raise ValueError('AT93C86A requires the reviewed Microchip order code, symbol and SN master')
            source = microchip_at93c86a_sn_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'nxp_sot96_1_courtyard':
            from working_oomp_populate_kicad_reviewed import NXP_SOT96_TRANSCEIVERS
            if (part_id not in NXP_SOT96_TRANSCEIVERS
                    or part.get('part_number_manufacturer') != NXP_SOT96_TRANSCEIVERS[part_id]
                    or selections.get('symbol') != 'OOMP_Custom:' + part_id
                    or source_id != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'):
                raise ValueError('SOT96-1 requires the reviewed NXP order code, symbol and SO8 master')
            source = ti_d8_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'onsemi_case751_max_body_courtyard':
            if source_id != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm':
                raise ValueError('onsemi case 751 courtyard requires the reviewed SOIC-8 master')
            source = ti_d8_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'xlsemi_xl1509_so8_courtyard':
            if source_id != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm':
                raise ValueError('XL1509 courtyard requires the reviewed SOIC-8 master')
            source = ti_d8_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'bourns_tc33x_max_courtyard':
            if source_id != 'Potentiometer_SMD:Potentiometer_Bourns_TC33X_Vertical':
                raise ValueError('TC33X courtyard requires the reviewed master')
            source = bourns_tc33x_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_lp0003a_straight':
            if source_id != 'Package_TO_SOT_THT:TO-92_Inline':
                raise ValueError('TI LP0003A requires the reviewed inline TO-92 master')
            source = ti_lp0003a_straight_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'microchip_mcp1700_tt':
            if source_id != 'Package_TO_SOT_SMD:SOT-23':
                raise ValueError('MCP1700 TT requires the reviewed SOT-23 master')
            source = microchip_mcp1700_tt_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'diodes_ap2127_sot23_5':
            if source_id != 'Package_TO_SOT_SMD:SOT-23-5':
                raise ValueError('AP2127 land pattern requires the reviewed SOT-23-5 master')
            source = diodes_ap2127_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_dbv0005a_tps613222a':
            if source_id != 'Package_TO_SOT_SMD:SOT-23-5':
                raise ValueError('TI DBV0005A land pattern requires the reviewed SOT-23-5 master')
            source = ti_dbv0005a_tps613222a_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') in ('everlight_pt204_tht', 'everlight_pt333_tht'):
            pattern = part['kicad_land_pattern']
            expected_source = {'everlight_pt204_tht': 'LED_THT:LED_D3.0mm', 'everlight_pt333_tht': 'LED_THT:LED_D5.0mm'}[pattern]
            if source_id != expected_source or remap is None or remap.get('numbers') != {'1': '2', '2': '1'}:
                raise ValueError('Everlight phototransistor requires reviewed master and remap')
            source = everlight_photo_tht_land_pattern(source, '3mm' if pattern == 'everlight_pt204_tht' else '5mm')
        if (part.get('kicad_land_pattern') == 'infineon_ms012aa_recommended_lands'
                and (variant == 'machine_solder' or (variant == 'hand_solder'
                     and part.get('id') == 'electronic_ic_driver_high_side_gate_driver_soic_8_infineon_ir2117strpbf'))):
            if source_id != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm':
                raise ValueError('Infineon MS-012AA lands require the reviewed SOIC-8 master')
            source = infineon_ms012aa_recommended_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'infineon_ms012aa_max_body_courtyard':
            if source_id != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm':
                raise ValueError('Infineon MS-012AA courtyard requires the reviewed SOIC-8 master')
            source = infineon_ms012aa_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'diodes_bcm857bs_sot363':
            if source_id != 'Package_TO_SOT_SMD:SOT-363_SC-70-6':
                raise ValueError('BCM857BS requires the reviewed SOT-363 master')
            source = diodes_bcm857bs_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_pw24_max_body_courtyard':
            if source_id != 'Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm':
                raise ValueError('TI PW24 requires the reviewed TSSOP-24 master')
            source = ti_pw24_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_pw24_example_lands':
            if source_id != 'Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm':
                raise ValueError('TI PW24 lands require the reviewed TSSOP-24 master')
            source = ti_pw24_example_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_pw20_example_lands':
            if source_id != 'Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm':
                raise ValueError('TI PW20 lands require the reviewed TSSOP-20 master')
            source = ti_pw20_example_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_dbq16_courtyard':
            if (part_id != 'electronic_ic_logic_quad_2_channel_fet_multiplexer_ssop_16_4_4mm_texas_instruments_sn74cb3q3257dbqr'
                    or source_id != 'Package_SO:SSOP-16_3.9x4.9mm_P0.635mm'):
                raise ValueError('TI DBQ16 requires the reviewed exact part and SSOP-16 master')
            source = ti_dbq16_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'nexperia_sot109_max_body_courtyard':
            if source_id != 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm':
                raise ValueError('SOT109 requires the reviewed SOIC-16 master')
            source = nexperia_sot109_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'exar_ssop20_recommended_lands':
            if (part_id != 'electronic_ic_interface_rs_232_transceiver_ssop_20_208mil_maxlinear_sp3223eea_l_tr'
                    or source_id != 'Package_SO:SSOP-20_5.3x7.2mm_P0.65mm'):
                raise ValueError('SP3223E requires the reviewed SSOP20 master')
            source = exar_ssop20_recommended_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'richtek_rt9742_tsot_lands':
            if (part_id != 'electronic_ic_power_management_high_side_power_switch_with_flag_tsot_23_5_richtek_rt9742cgj5'
                    or source_id != 'Package_TO_SOT_SMD:SOT-23-5'):
                raise ValueError('RT9742 TSOT requires the reviewed part and master')
            source = richtek_rt9742_land_pattern(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'atmel_tqfp_courtyard':
            expected = {
                'electronic_ic_microcontroller_8_bit_avr_16_kb_flash_tqfp_44_microchip_atmega16a_au': ('Package_QFP:TQFP-44_10x10mm_P0.8mm', 44),
                'electronic_ic_microcontroller_8_bit_avr_32_kb_flash_tqfp_44_microchip_atmega32a_au': ('Package_QFP:TQFP-44_10x10mm_P0.8mm', 44),
                'electronic_ic_microcontroller_8_bit_avr_128_kb_flash_tqfp_64_microchip_atmega128a_au': ('Package_QFP:TQFP-64_14x14mm_P0.8mm', 64),
            }
            if part_id not in expected or source_id != expected[part_id][0]:
                raise ValueError('Atmel TQFP requires the reviewed part and master')
            source = atmel_tqfp_courtyard(source, expected[part_id][1])
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'st_uc3845_so8_courtyard':
            if (part_id != 'electronic_ic_power_management_current_mode_pwm_controller_soic_8_stmicroelectronics_uc3845bd1013tr'
                    or source_id != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'):
                raise ValueError('ST UC3845 SO8 requires the reviewed part and master')
            source = ti_d8_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'microchip_tc7660_oa_lands':
            if (part_id != 'electronic_ic_power_management_charge_pump_voltage_inverter_soic_8_microchip_tc7660eoa713'
                    or source_id != 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm'):
                raise ValueError('Microchip TC7660 OA requires the reviewed part and master')
            source = microchip_tc7660_oa_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'microchip_soic14_sl_lands':
            if (part_id not in {'electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr',
                                'electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny1604_ssnr'}
                    or source_id != 'Package_SO:SOIC-14_3.9x8.7mm_P1.27mm'):
                raise ValueError('Microchip SOIC14 requires a reviewed part and master')
            source = microchip_soic14_sl_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_pw16_example_lands':
            if (part_id != 'electronic_ic_converter_analog_to_digital_converter_tssop_16_texas_instruments_ads1219ipw'
                    or source_id != 'Package_SO:TSSOP-16_4.4x5mm_P0.65mm'):
                raise ValueError('TI PW0016A requires a reviewed part and master')
            source = ti_pw16_example_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'onsemi_948aq_compatible_lands':
            if (part_id != 'electronic_ic_logic_octal_bus_buffer_tri_state_tssop_20_onsemi_74vhct244amtcx'
                    or source_id != 'Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm'):
                raise ValueError('onsemi 948AQ requires the reviewed part and master')
            source = onsemi_948aq_compatible_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'onsemi_case1201_lands':
            if (part_id != 'electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_onsemi_74lcx16374mtdx'
                    or source_id != 'Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm'):
                raise ValueError('onsemi case 1201-01 requires the reviewed part and master')
            source = onsemi_case1201_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'ti_dgg48_example_lands':
            if (part_id not in {'electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_texas_instruments_sn74lvch16245adggr',
                                'electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_texas_instruments_sn74abt162244dggr',
                                'electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_texas_instruments_sn74lvth162244dggr',
                                'electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_texas_instruments_sn74alvch16374dggr',
                                'electronic_ic_logic_16_bit_d_type_transparent_latch_tri_state_tssop_48_texas_instruments_sn74lvth16373dggr',
                                'electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_nexperia_74lvc16244adgg_118',
                                'electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_nexperia_74alvc164245dgg_11',
                                'electronic_ic_logic_16_bit_bus_transceiver_tri_state_tssop_48_nexperia_74lvc162245adgg_11',
                                'electronic_ic_logic_16_bit_d_type_flip_flop_tri_state_tssop_48_nexperia_74lvc16374adgg_118'}
                    or source_id != 'Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm'):
                raise ValueError('TI DGG48 requires the reviewed part and master')
            source = ti_dgg48_example_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'adi_rs28_compatible_lands':
            if (part_id != 'electronic_ic_interface_rs_232_transceiver_ssop_28_208mil_analog_devices_adm213earsz_reel'
                    or source_id != 'Package_SO:SSOP-28_5.3x10.2mm_P0.65mm'):
                raise ValueError('ADM213E requires the reviewed SSOP28 master')
            source = adi_rs28_compatible_lands(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'nxp_sot136_courtyard':
            if source_id != 'Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm':
                raise ValueError('SJA1000 requires the reviewed SOIC-28W master')
            source = nxp_sot136_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'avia_hx711_so16_courtyard':
            if source_id != 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm':
                raise ValueError('HX711 requires the reviewed SOIC-16 master')
            source = nexperia_sot109_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'cypress_cy2308_courtyard':
            if source_id != 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm':
                raise ValueError('CY2308 requires the reviewed SOIC-16 master')
            source = nexperia_sot109_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'st_so16_max_body_courtyard':
            if source_id != 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm':
                raise ValueError('ST SO16 courtyard requires the reviewed SOIC-16 master')
            source = nexperia_sot109_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'adi_r16_max_body_courtyard':
            if source_id != 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm':
                raise ValueError('ADI R-16 courtyard requires the reviewed SOIC-16 master')
            source = nexperia_sot109_courtyard(source)
        if variant == 'machine_solder' and part.get('kicad_land_pattern') == 'onsemi_751bg_max_body_courtyard':
            if source_id != 'Package_SO:SOIC-16_3.9x9.9mm_P1.27mm':
                raise ValueError('onsemi 751BG courtyard requires the reviewed SOIC-16 master')
            source = nexperia_sot109_courtyard(source)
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
        pattern = part.get('kicad_land_pattern')
        if pattern in reviewed_tht.EVIDENCE:
            source = reviewed_tht.footprint(source, part_id, pattern, source_id)
        footprint, mark_y = footprint_with_identity(source, part_id, mark, part.get('name_readable', part_id))
        filename = f'{variant}/{part_id}.kicad_mod'
        write_changed(output / filename, sx.document(footprint))
        # A replacement may keep the same filename but have no package model.
        if not sx.children(footprint, 'model'):
            retire_obsolete(output, [f'kicad_footprint_{variant}{ext}' for ext in ('.step', '_3d.png')], [])
        provenance = f'Source: `{source_id}`.'
        if pattern in reviewed_tht.EVIDENCE:
            provenance = reviewed_tht.EVIDENCE[pattern] + f' KiCad template `{source_id}`.'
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
                **reviewed_tht.EVIDENCE,
                'kemet_c1006_x5r_1210_ge_22uf': 'KEMET C1006_X5R p. 9, 1210 >=22 uF',
                'kemet_c1006_x5r_0603_density_b': 'KEMET C1006_X5R p. 9, 0603 density B',
                'kemet_c1003_c0g_0603_density_b': 'KEMET C1003_C0G p. 12, 0603 density B',
                'diodes_ds36196_sot23': 'Diodes DS36196 Rev 8-2 p. 5, suggested SOT-23 layout',
                'diodes_ds35415_sot23': 'Diodes DS35415 Rev 6-3 p. 6, suggested SOT-23 layout',
                'diodes_ds31735_sot23': 'Diodes DS31735 Rev 14-3 p. 6, suggested SOT-23 layout',
                'worldsemi_ws2812b_mini_v6': 'Worldsemi WS2812B-Mini-V6 V1.3 p. 2, recommended pad size and centres',
                'ti_dw24_max_body_courtyard': 'TI CD4067B SCHS052D p. 25 DW maximum dimensions and protrusions; KiCad pads retained; 0.25 mm courtyard margin',
                'ti_dw20_max_body_courtyard': 'TI DW0020A drawing pp. 1-2; KiCad pads retained; 0.25 mm courtyard margin around maximum body and protrusions',
                'ti_dw16_max_body_courtyard': 'TI UC3854 SLUS336A pp. 26-27 DW0016A; KiCad pads retained; 0.25 mm courtyard margin around maximum body and protrusions',
                'ti_d8_max_body_courtyard': 'TI D0008A drawing 4214825/C; KiCad pads retained; 0.25 mm courtyard margin around maximum body and end protrusions',
                'ti_dl48_courtyard': 'TI 4040048-3/F. Stock SSOP lands with 11.20 x 16.80 mm courtyard for maximum span and body including flash.',
                'microchip_at93c86a_sn': 'Microchip DS20006261A pp. 19-20, C04-2057-SN Rev E. 1.55 x 0.60 mm pads on 5.40 mm centres with 7.50 x 5.80 mm courtyard.',
                'nxp_sot96_1_courtyard': 'Philips SOT96-1, notes 1 and 2. Stock SO8 pads, rectangular 7.40 x 5.80 mm courtyard around 5.30 x 4.50 mm maximum body including protrusions.',
                'bourns_tc33x_max_courtyard': 'Bourns TC33 datasheet p. 1: recommended lands and toleranced TC33X-2 body courtyard',
                'ti_lp0003a_straight': 'TI TL431 SLVS543S pp. 72-73: LP0003A straight-lead example lands and maximum body courtyard',
                'microchip_mcp1700_tt': 'Microchip MCP1700 DS20001826F pp. 18-19: TT suggested SOT-23 lands and maximum body courtyard',
                'diodes_ap2127_sot23_5': 'Diodes AP2127 DS36478 Rev 7-2 pp. 18, 22: suggested SOT-23-5 pads and maximum body courtyard',
                'ti_dbv0005a_tps613222a': 'TI TPS61322 SLVSDY5E pp. 31-33: DBV0005A example lands and maximum body courtyard',
                'everlight_pt204_tht': 'Everlight PT204-6B DPT-0000293 Rev 2 p. 6: max flange and lead tolerances; 1.5 mm finished holes',
                'everlight_pt333_tht': 'Everlight PT333-3B DPT-0000468 Rev 2 p. 6: max flange and lead tolerances; 1.5 mm finished holes',
                'mdd_sm4007pl_sod123fl': 'MDD SM4001PL–SM4007PL rev 2025A4 pp. 1, 3: 1.2 mm square reference lands at 3.2 mm centres and maximum-envelope courtyard',
                'hottech_1n5819ws_sod323': 'Hottech 1N5817WS–1N5819WS datasheet p. 3: reference 0.7 mm square lands at 2.15 mm centres and maximum-envelope courtyard',
                'infineon_ms012aa_recommended_lands': 'International Rectifier IRS2103 datasheet p. 12 MS-012AA: 1.78 x 0.72 mm lands, 6.46 mm outer span, maximum body and protrusion courtyard',
                'infineon_ms012aa_max_body_courtyard': 'International Rectifier IR21531 rev P p. 7 and IRS2153D rev E p. 12: MS-012AA maximum body and flash, official lands retained; 0.25 mm courtyard margin',
                'st_uc3845_so8_courtyard': 'ST UC3842B family datasheet p. 13: SO8 maximum body and flash, compatible official lands; 0.25 mm courtyard margin',
                'richtek_rt9742_tsot_lands': 'Richtek RT9742 DS9742-10 p. 17: compatible TSOT-23-5 lands for lead and pitch limits and maximum body courtyard',
                'broadcom_hcpl_so8': 'Broadcom HCPL-0501 and HCPL-0600 datasheets p. 6: recommended 1.90 x 0.64 mm lands, 7.49 mm outer span; maximum body including flash and 0.25 mm courtyard margin',
                'liteon_ltv217': 'Lite-On LTV-217 datasheet p. 3: 0.8 mm pad width for 0.5 mm max lead width and 0.25 mm pitch tolerance; maximum-body courtyard',
                'liteon_ltv817s': 'Lite-On LTV-817S datasheet p. 5: compatible 1.52 x 1.78 mm lands and courtyard for 10.46 mm max span and 7.0 x 5.1 mm max body',
                'vishay_sfh6106': 'Vishay SFH6106 datasheet p. 7: 1.52 x 1.78 mm pads, 8.00 mm inside gap and maximum-body courtyard',
                'toshiba_mfsop6_courtyard': 'Toshiba 11-4C1 datasheet p. 1: 7.4 mm maximum lead span and 3.8 mm maximum body width; retain official lands and expand courtyard',
                'fairchild_fod817_smd': 'Fairchild FOD817 datasheet p. 5: 1.3 x 1.5 mm recommended lands, 9.0 mm row pitch; 10.46 mm maximum lead span and 0.25 mm courtyard margin',
                'onsemi_case751_max_body_courtyard': 'onsemi SOIC-8 case 751-07 issue AK; KiCad pads retained; 0.25 mm courtyard margin around maximum body and protrusions',
                'xlsemi_xl1509_so8_courtyard': 'XLSEMI XL1509 Rev 2 p. 13: 5.10 mm maximum body length, official SOIC-8 pads retained',
                'diodes_bcm857bs_sot363': 'Diodes BCM857BS DS37299 p. 4, suggested 0.60 x 0.42 mm pads and 1.90 mm row pitch; 0.25 mm courtyard margin',
                'ti_pw24_max_body_courtyard': 'TI PW0024A maximum body and 0.15 mm end protrusions; official pads retained; 0.25 mm courtyard margin',
                'ti_pw24_example_lands': 'TI PW0024A example lands and maximum body plus end protrusions; 0.25 mm courtyard margin',
                'ti_pw20_example_lands': 'TI PW0020A example lands; maximum body and 0.15 mm end protrusions; 0.25 mm courtyard margin',
                'ti_dbq16_courtyard': 'TI DBQ0016A: compatible official SSOP-16 lands; maximum body and 0.1524 mm end protrusions with 0.25 mm courtyard margin',
                'nexperia_sot109_max_body_courtyard': 'Nexperia SOT109-1 maximum body and 0.15 mm end protrusions; official pads retained; 0.25 mm courtyard margin',
                'exar_ssop20_recommended_lands': 'Exar SP3223E p. 18: 2.25 x 0.43 mm recommended lands, 4.30 mm gap, and maximum-body courtyard',
                'ti_dgg48_example_lands': 'TI DGG0048A example 1.5 x 0.3 mm lands on 7.5 mm rows; courtyard encloses maximum body and flash',
                'onsemi_case1201_lands': 'onsemi case 1201-01 recommended 1.00 x 0.32 mm lands on 7.45 mm rows; courtyard includes flash and geometric allowances',
                'adi_rs28_compatible_lands': 'ADI RS-28 and Exar SSOP20 share lead cross-section and pitch; Exar p. 18 compatible lands; ADI maximum-body courtyard',
                'nxp_sot136_courtyard': 'NXP SJA1000 p. 64: SOT136-1 max 18.1 x 7.6 mm body plus 0.15 mm end protrusions, official SO28 lands and maximum-body courtyard',
                'avia_hx711_so16_courtyard': 'Avia HX711 p. 9: 10.10 x 4.10 mm maximum body, official SOIC-16 lands retained and maximum-body courtyard',
                'cypress_cy2308_courtyard': 'Cypress CY2308 Rev C p. 13: 9.982 mm maximum body, official SOIC-16 lands retained and maximum-body courtyard',
                'st_so16_max_body_courtyard': 'ST SO16 drawing 0016020D: 10 mm maximum body, official pads retained, 0.4 mm end margin and 0.25 mm outside pads',
                'adi_r16_max_body_courtyard': 'Analog Devices R-16: 10 mm maximum body, official pads retained, 0.4 mm end margin and 0.25 mm outside pads',
                'onsemi_751bg_max_body_courtyard': 'onsemi 751BG: 10 mm maximum body, official pads retained, 0.4 mm end margin and 0.25 mm outside pads',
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
    if row.get('decision') == 'partial_approved':
        if partial_matches(row, assets):
            manifest['status'] = 'partial_approved'
            if row['symbol'] and row['machine_solder']:
                manifest['issues'] = issues = [
                    'Assets approved independently; the combined CAD set is not approved. '
                    + row['reason']]
            else:
                missing = 'footprints are' if row['symbol'] else 'symbol is'
                manifest['issues'] = issues = [
                    f'Approved partial CAD. The {missing} unavailable. Verify compatibility before board use.']
        else:
            manifest['status'] = 'needs_review'
            issues.append('Generated assets differ from the approved partial CAD set.')
    retire_obsolete(output, [item['file'] for item in old_manifest['assets']], [item['file'] for item in assets])
    write_report(output / 'manifest', manifest)
    write_changed(output / 'LICENSE.md', (ROOT / 'source_file/kicad_library/LICENSE.md').read_bytes())
    links = []
    for asset in assets:
        source = f"`{asset['source']}`"
        if asset.get('land_pattern') == KENTO_PATTERN:
            source = '[KENTO 3528R](../datasheet.pdf), printed pp. 2 and 7 (KiCad fields only from ' + source + ')'
        if asset.get('land_pattern') in reviewed_tht.EVIDENCE:
            source = asset['land_pattern_evidence'] + ' Template ' + source
        links.append(f"- [{asset['kind'].replace('_', ' ').title()}]({asset['file']}) — {source}")
    review = '\n'.join('- ' + issue for issue in issues) or 'All three assets are available.'
    if part.get('kicad_assembly_note'):
        review += '\n\n' + part['kicad_assembly_note']
    if row.get('decision') == 'mounting_hole':
        review += ('\n\nThe OOMP footprint uses the exact nominal finished opening. '
                   'Plated holes have a 0.50 mm ring. Unplated openings have no copper. '
                   'The courtyard extends 0.25 mm beyond the pad or cutout. '
                   'Check the fastener envelope and fabricator limits separately.')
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
        if row['status'] not in ('complete', 'not_applicable', 'partial_approved'):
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
            'needs_review': sum(row['status'] not in ('complete', 'not_applicable', 'partial_approved') for row in review)}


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
