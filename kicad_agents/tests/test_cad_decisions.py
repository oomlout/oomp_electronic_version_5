"""Rebuild five representative CAD records in temporary directories only."""

import copy
import pytest
import yaml

from kicad_agents import cad_review, mounting_holes
from kicad_agents import kicad_library_agent as cad
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_kicad_decisions import decisions
from working_oomp_populate_kicad_reviewed import reviewed_masters

TIMER = 'electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr'
ROUND = 'mechanical_mounting_hole_3_302_mm_round_plated'
SLOT = 'mechanical_mounting_hole_1_mm_x_2_mm_slot_unplated'
LOOSE = 'electronic_prototyping_breadboard_170_point_white_color'
# TL431CDR now has a reviewed symbol. Exercise the digest guard on a footprint-only approval.
PARTIAL = 'electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218'


@pytest.mark.parametrize('key', [
    'electronic_potentiometer_trimmer_through_hole_10_kilo_ohm_bourns_tc33x_2_103e',
    'electronic_potentiometer_trimmer_through_hole_1_mega_ohm_bourns_tc33x_2_105e',
])
def test_bourns_tc33x_terminals_and_recommended_lands(tmp_path, masters, monkeypatch, key):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    assert part['mounting'] == 'surface_mount' and 'package_drawing' not in part
    assert [part['pins'][f'pin_{n}']['name'] for n in (1, 2, 3)] == ['CCW', 'WIPER', 'CW']
    manifest, files = rebuild(tmp_path, key, masters, part)
    assert manifest['status'] == 'complete'
    pads = {str(p[1]): (tuple(map(float, cad.sx.child(p, 'at')[1:3])),
                        tuple(map(float, cad.sx.child(p, 'size')[1:3])))
            for p in cad.sx.children(files['machine_solder'], 'pad')}
    assert pads == {'1': ((-1.8, -1.), (1.2, 1.2)), '2': ((1.45, 0.), (1.5, 1.6)),
                    '3': ((-1.8, 1.), (1.2, 1.2))}
    courtyard, = [x for x in cad.sx.children(files['machine_solder'], 'fp_rect')
                  if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(courtyard, 'start')[1:])) == [-2.65, -1.9]
    assert list(map(float, cad.sx.child(courtyard, 'end')[1:])) == [2.45, 1.9]
    master = cad.sx.parse(masters.footprint_path(reviewed_masters()[key]['machine_solder']).read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('1.3')
    with pytest.raises(ValueError, match='reviewed Bourns master'):
        cad.bourns_tc33x_courtyard(master)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Device:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_land_pattern' not in changed[key]


@pytest.mark.parametrize('key,symbol', [
    (TIMER, 'Timer:NE555D'),
    ('electronic_ic_timer_555_timer_soic_8_texas_instruments_tlc555cd', 'Timer:TLC555xD'),
    ('electronic_ic_timer_555_precision_timer_soic_8_texas_instruments_sa555dr', 'Timer:SA555D'),
    ('electronic_ic_timer_555_precision_timer_soic_8_texas_instruments_tlc555cdr', 'Timer:TLC555xD'),
    ('electronic_ic_timer_555_precision_timer_soic_8_texas_instruments_tlc555idr', 'Timer:TLC555xD'),
])
def test_reviewed_timers_survive_population_and_have_individual_pins(tmp_path, masters, key, symbol):
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    assert reviewed_masters()[key]['symbol'] == symbol
    assert key not in decisions()
    assert part['kicad']['symbol'] == symbol and part['kicad']['hand_solder'] == ''
    assert part['kicad']['allow_project_fallback'] is False
    manifest, files = rebuild(tmp_path, key, masters, part)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): cad.sx.value(p, 'name')
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == dict(zip('12345678', ['GND', 'TRIG', 'OUT', '~{RST}', 'CONT', 'THRES', 'DISCH', 'VCC']))
    pads = cad.sx.children(files['machine_solder'], 'pad')
    assert {pad[1] for pad in pads} == set('12345678')
    assert all(list(map(float, cad.sx.child(pad, 'size')[1:])) == [1.95, 0.6] for pad in pads)


@pytest.mark.parametrize('key,symbol', [
    ('electronic_ic_amplifier_operational_amplifier_dual_soic_8_texas_instruments_lm358dr', 'Amplifier_Operational:LM358'),
    ('electronic_ic_amplifier_operational_amplifier_dual_jfet_input_soic_8_texas_instruments_tl072idr', 'Amplifier_Operational:TL072'),
    ('electronic_ic_amplifier_operational_amplifier_dual_jfet_input_soic_8_texas_instruments_tl082idr', 'Amplifier_Operational:TL082'),
    ('electronic_ic_amplifier_operational_amplifier_dual_jfet_low_power_soic_8_texas_instruments_tl062idr', 'Amplifier_Operational:TL062'),
    ('electronic_ic_amplifier_operational_amplifier_dual_low_power_soic_8_texas_instruments_tlc27l2cdr', 'Amplifier_Operational:TLC272'),
    ('electronic_ic_amplifier_operational_amplifier_dual_cmos_soic_8_texas_instruments_tlc27m2cdr', 'Amplifier_Operational:TLC27M2xD'),
    ('electronic_ic_amplifier_operational_amplifier_dual_rail_to_rail_soic_8_texas_instruments_tlc2272cdr', 'Amplifier_Operational:TLC272'),
    ('electronic_ic_amplifier_operational_amplifier_dual_rail_to_rail_soic_8_stmicroelectronics_ts912bidt', 'Amplifier_Operational:TS912'),
    ('electronic_ic_amplifier_operational_amplifier_dual_soic_8_stmicroelectronics_tjm4558cdt', 'Amplifier_Operational:RC4558'),
    ('electronic_ic_amplifier_operational_amplifier_dual_jfet_low_power_soic_8_stmicroelectronics_tl062cdt', 'Amplifier_Operational:TL062'),
])
def test_reviewed_dual_amplifiers_keep_separate_channels_and_supply(tmp_path, masters, key, symbol):
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    assert key not in decisions() and reviewed_masters()[key]['symbol'] == symbol
    assert part['kicad']['symbol'] == symbol and part['kicad']['hand_solder'] == ''
    assert part['kicad']['allow_project_fallback'] is False
    manifest, files = rebuild(tmp_path, key, masters, part)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    units = [{cad.sx.value(pin, 'number'): (cad.sx.value(pin, 'name'), pin[1])
              for pin in cad.sx.children(unit, 'pin')}
             for unit in cad.sx.children(sym, 'symbol')]
    assert units == [
        {'1': ('', 'output'), '2': ('-', 'input'), '3': ('+', 'input')},
        {'5': ('+', 'input'), '6': ('-', 'input'), '7': ('', 'output')},
        {'4': ('V-', 'power_in'), '8': ('V+', 'power_in')},
    ]
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set('12345678')


@pytest.mark.parametrize('key,symbol', [
    ('electronic_ic_amplifier_operational_amplifier_single_jfet_input_soic_8_stmicroelectronics_tl081cdt', 'Amplifier_Operational:TL081'),
    ('electronic_ic_amplifier_operational_amplifier_single_soic_8_stmicroelectronics_ua741cdt', 'Amplifier_Operational:LM741'),
])
def test_single_amplifiers_keep_offset_and_nc_pins(tmp_path, masters, key, symbol):
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    assert key not in decisions() and reviewed_masters()[key]['symbol'] == symbol
    manifest, files = rebuild(tmp_path, key, masters, part)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(pin, 'number'): (cad.sx.value(pin, 'name'), pin[1])
            for unit in cad.sx.children(sym, 'symbol') for pin in cad.sx.children(unit, 'pin')}
    assert pins == {'1': ('NULL', 'input'), '2': ('-', 'input'), '3': ('+', 'input'),
                    '4': ('V-', 'power_in'), '5': ('NULL', 'input'), '6': ('', 'output'),
                    '7': ('V+', 'power_in'), '8': ('NC', 'no_connect')}
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set('12345678')


def test_comparator_outputs_remain_open_type(tmp_path, masters):
    key = 'electronic_ic_comparator_dual_differential_comparator_soic_8_stmicroelectronics_ts393idt'
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    assert key not in decisions() and reviewed_masters()[key]['symbol'] == 'Comparator:LM393'
    manifest, files = rebuild(tmp_path, key, masters, part)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(pin, 'number'): pin[1] for unit in cad.sx.children(sym, 'symbol')
            for pin in cad.sx.children(unit, 'pin')}
    assert pins == {'1': 'open_collector', '2': 'input', '3': 'input', '4': 'power_in',
                    '5': 'input', '6': 'input', '7': 'open_collector', '8': 'power_in'}


@pytest.mark.parametrize('key,symbol,address', [
    ('electronic_ic_memory_i2c_eeprom_16_kbit_soic_8_microchip_24lc16bt_i_sn', 'Memory_EEPROM:AT24CS16-SSHM', 0),
    ('electronic_ic_memory_i2c_eeprom_16_kbit_soic_8_microchip_at24c16c_sshm_t', 'Memory_EEPROM:AT24CS16-SSHM', 0),
    ('electronic_ic_memory_i2c_eeprom_2_kbit_soic_8_microchip_24lc02bt_i_sn', 'Memory_EEPROM:AT24CS16-SSHM', 0),
    ('electronic_ic_memory_i2c_eeprom_4_kbit_soic_8_microchip_at24c04c_sshm_t', 'Memory_EEPROM:AT24CS04-SSHM', 2),
    ('electronic_ic_memory_i2c_eeprom_1_kbit_soic_8_microchip_24lc01bt_i_sn', 'Memory_EEPROM:AT24CS16-SSHM', 0),
    ('electronic_ic_memory_i2c_eeprom_8_kbit_soic_8_microchip_24lc08bt_i_sn', 'Memory_EEPROM:AT24CS16-SSHM', 0),
    ('electronic_ic_memory_i2c_eeprom_2_kbit_soic_8_microchip_at24c02c_sshm_t', 'Memory_EEPROM:24LC02', 3),
    ('electronic_ic_memory_i2c_eeprom_64_kbit_soic_8_microchip_24lc64t_i_sn', 'Memory_EEPROM:24LC64', 3),
    ('electronic_ic_memory_i2c_eeprom_64_kbit_soic_8_microchip_at24c64d_sshm_t', 'Memory_EEPROM:24LC64', 3),
    ('electronic_ic_memory_i2c_eeprom_128_kbit_soic_8_microchip_at24c128c_sshm_t', 'Memory_EEPROM:24LC128', 3),
    ('electronic_ic_memory_i2c_eeprom_256_kbit_soic_8_microchip_24lc256t_i_sn', 'Memory_EEPROM:24LC256', 3),
    ('electronic_ic_memory_i2c_eeprom_256_kbit_soic_8_microchip_at24c256c_sshl_t', 'Memory_EEPROM:24LC256', 3),
])
def test_reviewed_eeproms_keep_address_and_bus_pins(tmp_path, masters, key, symbol, address):
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    assert key not in decisions() and reviewed_masters()[key]['symbol'] == symbol
    manifest, files = rebuild(tmp_path, key, masters, part)
    assert manifest['status'] == 'complete' and part['kicad']['allow_project_fallback'] is False
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(pin, 'number'): (cad.sx.value(pin, 'name'), pin[1])
            for unit in cad.sx.children(sym, 'symbol') for pin in cad.sx.children(unit, 'pin')}
    expected = {'1': ('NC', 'no_connect'), '2': ('NC', 'no_connect'), '3': ('NC', 'no_connect'),
                '4': ('GND', 'power_in'), '5': ('SDA', 'bidirectional'), '6': ('SCL', 'input'),
                '7': ('WP', 'input'), '8': ('VCC', 'power_in')}
    if address >= 2:
        expected.update({'2': ('A1', 'input'), '3': ('A2', 'input')})
    if address == 3:
        expected['1'] = ('A0', 'input')
    assert pins == expected
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set('12345678')


@pytest.mark.parametrize('key,symbol', [
    ('electronic_ic_memory_microwire_eeprom_1_kbit_soic_8_microchip_at93c46dn_sh_t', 'Memory_EEPROM:93CxxC'),
    ('electronic_ic_memory_microwire_eeprom_2_kbit_soic_8_microchip_93lc56bt_i_sn', 'Memory_EEPROM:93LCxxB'),
    ('electronic_ic_memory_spi_eeprom_16_kbit_soic_8_microchip_at25160b_sshl_t', 'Memory_EEPROM:25LCxxx'),
    ('electronic_ic_memory_spi_eeprom_64_kbit_soic_8_microchip_25lc640t_i_sn', 'Memory_EEPROM:25LCxxx'),
])
def test_serial_eeproms_keep_control_and_data_pins(tmp_path, masters, key, symbol):
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    assert key not in decisions() and reviewed_masters()[key]['symbol'] == symbol
    manifest, files = rebuild(tmp_path, key, masters, part)
    assert manifest['status'] == 'complete' and part['kicad']['allow_project_fallback'] is False
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(pin, 'number'): (cad.sx.value(pin, 'name'), pin[1])
            for unit in cad.sx.children(sym, 'symbol') for pin in cad.sx.children(unit, 'pin')}
    if symbol.endswith('25LCxxx'):
        expected = {'1': ('~{CS}', 'input'), '2': ('MISO', 'tri_state'), '3': ('~{WP}', 'input'),
                    '4': ('GND', 'power_in'), '5': ('MOSI', 'input'), '6': ('SCK', 'input'),
                    '7': ('~{HOLD}', 'input'), '8': ('VCC', 'power_in')}
    else:
        expected = {'1': ('CS', 'input'), '2': ('SCLK', 'input'), '3': ('DI', 'input'),
                    '4': ('DO', 'tri_state'), '5': ('GND', 'power_in'),
                    '6': ('ORG', 'input') if symbol.endswith('93CxxC') else ('NC', 'no_connect'),
                    '7': ('NC', 'no_connect'), '8': ('VCC', 'power_in')}
    assert pins == expected
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set('12345678')


@pytest.mark.parametrize('key', [
    'electronic_ic_interface_rs485_rs422_transceiver_soic_8_texas_instruments_sn75176bdr',
    'electronic_ic_interface_rs_485_transceiver_soic_8_texas_instruments_sn65hvd3082edr',
])
def test_rs485_transceivers_keep_enable_polarity_and_bus_pins(tmp_path, masters, key):
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    assert key not in decisions() and reviewed_masters()[key]['symbol'] == 'Interface_UART:MAX485E'
    manifest, files = rebuild(tmp_path, key, masters, part)
    assert manifest['status'] == 'complete' and part['kicad']['allow_project_fallback'] is False
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(pin, 'number'): (cad.sx.value(pin, 'name'), pin[1])
            for unit in cad.sx.children(sym, 'symbol') for pin in cad.sx.children(unit, 'pin')}
    assert pins == {'1': ('RO', 'output'), '2': ('~{RE}', 'input'), '3': ('DE', 'input'),
                    '4': ('DI', 'input'), '5': ('GND', 'power_in'), '6': ('A', 'bidirectional'),
                    '7': ('B', 'bidirectional'), '8': ('VCC', 'power_in')}
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set('12345678')


@pytest.fixture(scope='module')
def masters():
    try:
        return cad.Masters()
    except FileNotFoundError as exc:
        pytest.skip(str(exc))


def rebuild(tmp_path, key, masters, part=None):
    part = part or cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    add_kicad_details(part)
    path = tmp_path / 'parts' / key
    path.mkdir(parents=True, exist_ok=True)
    (path / 'working.yaml').write_text(yaml.safe_dump(part), encoding='utf8')
    candidates = {key: {'symbols': ['Device:R'], 'footprints': ['MountingHole:MountingHole_3mm']}}
    manifest = cad.build_part(path, masters, candidates)
    if manifest['status'] != 'needs_review':
        assert cad.library_current(part, path, masters, candidates)
    assets = {a['kind']: cad.sx.parse((path / 'data/kicad' / a['file']).read_text(encoding='utf8'))
              for a in manifest['assets']}
    return manifest, assets


@pytest.mark.parametrize('suffix, names, types', [
    ('tja1020t_cm_118', 'RXD NSLP NWAKE TXD GND LIN BAT INH',
     'open_collector input input bidirectional power_in bidirectional power_in output'),
    ('tja1040t_cm_118', 'TXD GND VCC RXD SPLIT CANL CANH STB',
     'input power_in power_in output output bidirectional bidirectional input'),
    ('tja1050t_cm_118', 'TXD GND VCC RXD Vref CANL CANH S',
     'input power_in power_in output output bidirectional bidirectional input'),
])
def test_nxp_sot96_transceiver(tmp_path, masters, suffix, names, types):
    key, = (k for k in reviewed_masters() if k.endswith('_' + suffix))
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete' and 'hand_solder' not in files
    symbol, = cad.sx.children(files['symbol'], 'symbol')
    pins = {int(cad.sx.value(p, 'number')): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == dict(enumerate(zip(names.split(), types.split(), strict=True), 1))
    footprint = files['machine_solder']
    stock = cad.sx.parse(masters.footprint_path(reviewed_masters()[key]['machine_solder']).read_text(encoding='utf8'))
    assert cad.sx.children(footprint, 'pad') == cad.sx.children(stock, 'pad')
    court, = [item for item in cad.sx.children(footprint, 'fp_rect') if cad.sx.value(item, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(court, 'start')[1:])) == [-3.7, -2.9]
    assert list(map(float, cad.sx.child(court, 'end')[1:])) == [3.7, 2.9]
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    part['part_number_manufacturer'] = part['part_number_manufacturer'].split('/')[0]
    with pytest.raises(ValueError, match='reviewed NXP order code'):
        rebuild(tmp_path, key, masters, part)


@pytest.mark.parametrize('suffix', ['r3000', 'sp3232eben_l_tr', 'sn74abt162244dlrg4', 'sn74lvth16245adlr'])
def test_ordered_variants_and_stock_pads(tmp_path, masters, suffix):
    key, = (k for k in reviewed_masters() if k.endswith('_' + suffix))
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    manifest, files = rebuild(tmp_path, key, masters, part)
    assert manifest['status'] == 'complete'
    assert ('hand_solder' in files) == (suffix == 'r3000')
    symbol, = cad.sx.children(files['symbol'], 'symbol')
    pin_map = {int(cad.sx.value(p, 'number')): (cad.sx.value(p, 'name'), p[1])
               for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
    stock = cad.sx.parse(masters.footprint_path(part['kicad']['machine_solder']).read_text(encoding='utf8'))
    pads = cad.sx.children(stock, 'pad')
    assert cad.sx.children(files['machine_solder'], 'pad') == pads
    assert len(pin_map) == len(pads) == len(part['pins'])
    if suffix == 'r3000':
        assert pin_map == {1: ('K', 'passive'), 2: ('A', 'passive')}
        assert cad.sx.children(files['hand_solder'], 'pad') == pads
        assert [float(cad.sx.value(p, 'drill')) for p in pads] == [1.1, 1.1]
        part['part_number_lcsc'] = 'other'
    elif suffix == 'sp3232eben_l_tr':
        names = 'C1+ VS+ C1- C2+ C2- VS- T2OUT R2IN R2OUT T2IN T1IN R1OUT R1IN T1OUT GND VCC'
        types = 'passive power_out passive passive passive power_out output input output input input output input output power_in power_in'
        assert pin_map == dict(enumerate(zip(names.split(), types.split(), strict=True), 1))
        part['part_number_manufacturer'] = 'SP3232EBEY-L/TR'
    else:
        for n, (name, kind) in pin_map.items():
            label = part['pins'][f'pin_{n}']['name']
            assert name == (f'~{{{label}}}' if label.endswith('OE') else label)
            if label in ('GND', 'VCC'):
                assert kind == ('power_in' if n in (4, 7) else 'passive')
            elif label.endswith(('OE', 'DIR')):
                assert kind == 'input'
            elif suffix == 'sn74lvth16245adlr':
                assert kind == 'bidirectional'
            else:
                assert kind == ('tri_state' if 'Y' in label else 'input')
        court, = [x for x in cad.sx.children(files['machine_solder'], 'fp_rect')
                  if cad.sx.value(x, 'layer') == 'F.CrtYd']
        assert list(map(float, cad.sx.child(court, 'end')[1:])) == [5.6, 8.4]
        cad.sx.child(pads[0], 'at')[1] = cad.sx.Atom('-4.6')
        with pytest.raises(ValueError, match='reviewed SSOP48'):
            cad.ti_dl48_courtyard(stock)
        part['part_number_manufacturer'] = part['part_number_manufacturer'].replace('DLR', 'DGGR')
    with pytest.raises(ValueError, match='expected reviewed order'):
        rebuild(tmp_path, key, masters, part)


def test_at93c86a_sn_order_and_lands(tmp_path, masters):
    key = 'electronic_ic_memory_microwire_eeprom_16_kbit_soic_8_microchip_at93c86a_10su_2_7t'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete' and 'hand_solder' not in files
    symbol, = cad.sx.children(files['symbol'], 'symbol')
    pins = {int(cad.sx.value(p, 'number')): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(unit, 'pin')}
    names = 'CS SCLK DI DO GND ORG NC VCC'.split()
    types = 'input input input tri_state power_in input no_connect power_in'.split()
    assert pins == dict(enumerate(zip(names, types, strict=True), 1))
    footprint = files['machine_solder']
    pads = cad.sx.children(footprint, 'pad')
    assert len(pads) == 8
    for i, pad in enumerate(sorted(pads, key=lambda p: int(p[1])), 1):
        assert int(pad[1]) == i
        assert list(map(float, cad.sx.child(pad, 'size')[1:])) == [1.55, 0.60]
        x, y = (-2.7, (i - 2.5) * 1.27) if i <= 4 else (2.7, (6.5 - i) * 1.27)
        assert list(map(float, cad.sx.child(pad, 'at')[1:3])) == pytest.approx([x, y])
    court, = [r for r in cad.sx.children(footprint, 'fp_rect') if cad.sx.value(r, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(court, 'start')[1:])) == [-3.75, -2.9]
    assert list(map(float, cad.sx.child(court, 'end')[1:])) == [3.75, 2.9]
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    part['part_number_manufacturer'] = 'AT93C86A-10SU-2.7'
    with pytest.raises(ValueError, match='reviewed Microchip order code'):
        rebuild(tmp_path, key, masters, part)


def test_littelfuse_451_recommended_lands_and_courtyard(tmp_path, masters):
    key = 'electronic_fuse_2410_disposable_littelfuse_0451001_mrl'
    part = cad_review.load_yaml(cad.ROOT / 'parts' / key / 'working.yaml')
    assert part['dimensions_mm'] == {'length': 6.1, 'width': 2.69, 'height': 2.69}
    manifest, files = rebuild(tmp_path, key, masters, part)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): str(p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': 'passive', '2': 'passive'}
    footprint = files['machine_solder']
    pads = {str(p[1]): (tuple(map(float, cad.sx.child(p, 'at')[1:3])),
                        tuple(map(float, cad.sx.child(p, 'size')[1:3])))
            for p in cad.sx.children(footprint, 'pad')}
    assert pads == {'1': ((-2.455, 0.), (1.96, 3.15)),
                    '2': ((2.455, 0.), (1.96, 3.15))}
    lines = [x for x in cad.sx.children(footprint, 'fp_line')
             if cad.sx.value(x, 'layer') == 'F.CrtYd']
    points = {tuple(map(float, cad.sx.child(line, end)[1:3]))
              for line in lines for end in ('start', 'end')}
    assert points == {(-3.69, -1.83), (-3.69, 1.83), (3.69, -1.83), (3.69, 1.83)}
    assert 'hand_solder' not in files


def test_ti_tl431aclp_straight_leads_and_pin_order(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_power_management_adjustable_shunt_voltage_reference_to_92_3_texas_instruments_tl431aclp'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), str(p[1]))
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': ('K', 'passive'), '2': ('A', 'passive'), '3': ('REF', 'passive')}
    fp = files['machine_solder']
    pads = {str(p[1]): (tuple(map(float, cad.sx.child(p, 'at')[1:3])),
                        tuple(map(float, cad.sx.child(p, 'size')[1:3])), float(cad.sx.child(p, 'drill')[1]))
            for p in cad.sx.children(fp, 'pad')}
    assert pads == {str(n): ((1.27 * (n-1), 0.), (1.07, 1.5), .85) for n in (1, 2, 3)}
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-1.6, -2.95]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [4.15, 2.45]
    path = masters.footprint_path('Package_TO_SOT_THT:TO-92_Inline')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'drill')[1] = cad.sx.Atom('0.9')
    with pytest.raises(ValueError, match='reviewed inline TO-92 master'):
        cad.ti_lp0003a_straight_land_pattern(master)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Reference_Voltage:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_tl431aclp_review_verified' not in changed[key]
    assert 'kicad_land_pattern' not in changed[key]


@pytest.mark.parametrize('suffix,master', [('st202cdr', 'MAX202'), ('st202ecdr', 'MAX202'),
                                           ('st232cdr', 'MAX232'), ('st232ebdr', 'MAX232')])
def test_st_rs232_so16_pinout_and_body_clearance(tmp_path, masters, suffix, master):
    key = 'electronic_ic_interface_rs_232_transceiver_soic_16_stmicroelectronics_' + suffix
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    symbol_asset, = [a for a in manifest['assets'] if a['kind'] == 'symbol']
    assert symbol_asset['source'] == 'Interface_UART:' + master
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), str(p[1]))
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    expected = [('C1+', 'passive'), ('VS+', 'power_out'), ('C1-', 'passive'),
                ('C2+', 'passive'), ('C2-', 'passive'), ('VS-', 'power_out'),
                ('T2OUT', 'output'), ('R2IN', 'input'), ('R2OUT', 'output'), ('T2IN', 'input'),
                ('T1IN', 'input'), ('R1OUT', 'output'), ('R1IN', 'input'), ('T1OUT', 'output'),
                ('GND', 'power_in'), ('VCC', 'power_in')]
    assert pins == dict(zip(map(str, range(1, 17)), expected))
    fp = files['machine_solder']
    master_fp = cad.sx.parse(masters.footprint_path('Package_SO:SOIC-16_3.9x9.9mm_P1.27mm').read_text(encoding='utf8'))
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, 'pad')] == [cad.sx.dumps(p) for p in cad.sx.children(master_fp, 'pad')]
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-3.7, -5.4]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [3.7, 5.4]


def test_adi_adm202e_numbered_pins_and_r16_clearance(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters, reviewed_masters
    key = 'electronic_ic_interface_rs_232_transceiver_soic_16_analog_devices_adm202earnz_reel'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), str(p[1]))
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    expected = [('C1+', 'passive'), ('VS+', 'power_out'), ('C1-', 'passive'),
                ('C2+', 'passive'), ('C2-', 'passive'), ('VS-', 'power_out'),
                ('T2OUT', 'output'), ('R2IN', 'input'), ('R2OUT', 'output'), ('T2IN', 'input'),
                ('T1IN', 'input'), ('R1OUT', 'output'), ('R1IN', 'input'), ('T1OUT', 'output'),
                ('GND', 'power_in'), ('VCC', 'power_in')]
    assert pins == dict(zip(map(str, range(1, 17)), expected))
    fp = files['machine_solder']
    master = cad.sx.parse(masters.footprint_path('Package_SO:SOIC-16_3.9x9.9mm_P1.27mm').read_text(encoding='utf8'))
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, 'pad')] == [cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-3.7, -5.4]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [3.7, 5.4]
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Interface_UART:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_land_pattern' not in changed[key]


def test_onsemi_74vhc123a_timing_and_package(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters, reviewed_masters
    key = 'electronic_ic_logic_dual_retriggerable_monostable_multivibrator_soic_16_onsemi_74vhc123amx'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), str(p[1]), str(p[2]))
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    expected = [('A','input','inverted'), ('B','input','line'), ('Clr','input','inverted'),
                ('~{Q}','output','line'), ('Q','output','line'), ('Cext','passive','line'),
                ('RCext','passive','line'), ('GND','power_in','line'), ('A','input','inverted'),
                ('B','input','line'), ('Clr','input','inverted'), ('~{Q}','output','line'),
                ('Q','output','line'), ('Cext','passive','line'), ('RCext','passive','line'),
                ('VCC','power_in','line')]
    assert pins == dict(zip(map(str, range(1, 17)), expected))
    fp = files['machine_solder']
    master = cad.sx.parse(masters.footprint_path('Package_SO:SOIC-16_3.9x9.9mm_P1.27mm').read_text(encoding='utf8'))
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, 'pad')] == [cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-3.7, -5.4]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [3.7, 5.4]
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', '74xx:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_land_pattern' not in changed[key]
    assert 'kicad_pin_electrical_types' not in changed[key]


def test_xl1509_fixed_regulator_pinout_and_so8_courtyard(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters, reviewed_masters
    key = 'electronic_ic_power_management_buck_converter_soic_8_xlsemi_xl1509_5_0e1'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), str(p[1]))
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    expected = [('VIN','power_in'), ('OUT','power_out'), ('FB','input'), ('~{EN}','input'),
                ('GND','power_in'), ('GND','passive'), ('GND','passive'), ('GND','passive')]
    assert pins == dict(zip(map(str, range(1, 9)), expected))
    fp = files['machine_solder']
    master = cad.sx.parse(masters.footprint_path('Package_SO:SOIC-8_3.9x4.9mm_P1.27mm').read_text(encoding='utf8'))
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, 'pad')] == [cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-3.7, -2.9]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [3.7, 2.9]
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Regulator_Switching:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_land_pattern' not in changed[key]
    assert 'kicad_power_review_verified' not in changed[key]


def test_ap2127_fixed_regulator_manufacturer_lands(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), str(p[1]))
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': ('VIN', 'power_in'), '2': ('GND', 'power_in'), '3': ('EN', 'input'),
                    '4': ('NC', 'no_connect'), '5': ('VOUT', 'power_out')}
    fp = files['machine_solder']
    pads = {str(p[1]): (tuple(map(float, cad.sx.child(p, 'at')[1:3])),
                         tuple(map(float, cad.sx.child(p, 'size')[1:3]))) for p in cad.sx.children(fp, 'pad')}
    assert pads == {str(n): ((-1.3 if n <= 3 else 1.3, y), (1., .7))
                    for n, y in [(1, -.95), (2, 0.), (3, .95), (4, .95), (5, -.95)]}
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-2.05, -1.8]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [2.05, 1.8]
    assert all(list(map(float, cad.sx.child(p, 'size')[1:3])) == [1.56, .65]
               for p in cad.sx.children(files['hand_solder'], 'pad'))
    with pytest.raises(ValueError, match='reviewed SOT-23-5 master pads'):
        cad.diodes_ap2127_land_pattern(fp)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Regulator_Linear:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_ap2127_review_verified' not in changed[key]
    assert 'kicad_land_pattern' not in changed[key]


def test_tl7705_reset_outputs_and_soic_courtyard(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_power_management_voltage_supervisor_5_volt_soic_8_texas_instruments_tl7705bidr'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), str(p[1]))
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': ('REF', 'output'), '2': ('~{RESIN}', 'input'), '3': ('CT', 'passive'),
                    '4': ('GND', 'power_in'), '5': ('~{RESET}', 'open_collector'),
                    '6': ('RESET', 'open_emitter'), '7': ('SENSE', 'input'), '8': ('VCC', 'power_in')}
    fp = files['machine_solder']
    master = cad.sx.parse(masters.footprint_path('Package_SO:SOIC-8_3.9x4.9mm_P1.27mm').read_text(encoding='utf8'))
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, 'pad')] == [cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-3.7, -2.9]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [3.7, 2.9]
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Power_Supervisor:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_land_pattern' not in changed[key]
    assert 'kicad_pin_electrical_types' not in changed[key]


@pytest.mark.parametrize('size,mpn,corners', [
    ('3', 'pt204_6b', ((-1.25, -2.35), (3.79, 2.35))),
    ('5', 'pt333_3b', ((-2.08, -3.35), (4.62, 3.35))),
])
def test_everlight_phototransistor_polarity_and_holes(tmp_path, masters, monkeypatch, size, mpn, corners):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = f'electronic_phototransistor_through_hole_{size}_mm_everlight_{mpn}'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): cad.sx.value(p, 'name')
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': 'E', '2': 'C'}
    fp = files['machine_solder']
    pads = {str(p[1]): p for p in cad.sx.children(fp, 'pad')}
    assert set(pads) == {'1', '2'}
    for number, x, shape in [('1', 2.54, 'rect'), ('2', 0., 'circle')]:
        p = pads[number]
        assert p[3] == shape
        assert tuple(map(float, cad.sx.child(p, 'at')[1:3])) == (x, 0.)
        assert tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (2., 2.)
        assert float(cad.sx.child(p, 'drill')[1]) == 1.5
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:])) == corners[0]
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:])) == corners[1]
    with pytest.raises(ValueError, match='reviewed remapped LED master pads'):
        cad.everlight_photo_tht_land_pattern(fp, size + 'mm')
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Device:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_everlight_photo_verified' not in changed[key]
    assert 'kicad_land_pattern' not in changed[key]


def test_default_silk_reingestion(tmp_path, masters, monkeypatch):
    part = cad_review.load_yaml(cad.ROOT / 'parts' / TIMER / 'working.yaml')
    assert not part.get('kicad_review_blocked')
    if TIMER in decisions():
        held, files = rebuild(tmp_path, TIMER, masters, part)
        assert held['status'] == 'needs_review' and not files
        # Simulate promotion in memory. This tests the mechanics only.
        monkeypatch.delitem(decisions(), TIMER)
        part['kicad']['hand_solder'] = masters.hand_solder(part['kicad']['machine_solder'])
    else:
        assert TIMER in reviewed_masters()
    manifest, files = rebuild(tmp_path, TIMER, masters, part)
    assert manifest['status'] == 'complete'
    sx = cad.sx
    symbol, = sx.children(files['symbol'], 'symbol')
    pins = {sx.value(p, 'number'): sx.value(p, 'name') for u in sx.children(symbol, 'symbol')
            for p in sx.children(u, 'pin')}
    assert pins == dict(zip('12345678', ['GND', 'TRIG', 'OUT', '~{RST}', 'CONT', 'THRES', 'DISCH', 'VCC']))
    assert {p[1] for p in sx.children(files['machine_solder'], 'pad')} == set(pins)
    assert part['kicad']['allow_project_fallback'] is False


@pytest.mark.parametrize('key,number,kind,shape,size,drill', [
    (ROUND, '1', 'thru_hole', 'circle', [4.302, 4.302], ['3.302']),
    (SLOT, '', 'np_thru_hole', 'oval', [1, 2], ['oval', '1', '2']),
])
def test_openings(tmp_path, masters, key, number, kind, shape, size, drill):
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    assert files['machine_solder'] == files['hand_solder']
    pad, = cad.sx.children(files['machine_solder'], 'pad')
    assert pad[1:4] == [number, kind, shape]
    assert list(map(float, cad.sx.child(pad, 'size')[1:])) == size
    assert cad.sx.child(pad, 'drill')[1:] == drill
    assert cad.sx.child(pad, 'layers')[1:] == ['*.Cu', '*.Mask']
    symbol, = cad.sx.children(files['symbol'], 'symbol')
    assert [cad.sx.value(p, 'number') for u in cad.sx.children(symbol, 'symbol')
            for p in cad.sx.children(u, 'pin')] == ([number] if number else [])


def test_off_board_is_scoped(tmp_path, masters):
    manifest, files = rebuild(tmp_path, LOOSE, masters)
    assert manifest['status'] == 'not_applicable' and manifest['reason'] and not files
    part = cad_review.load_yaml(cad.ROOT / 'parts' / LOOSE / 'working.yaml')
    part['taxonomy_3'] = 'other'
    with pytest.raises(ValueError, match='non-PCB'):
        rebuild(tmp_path, 'other', masters, part)


def test_partial_footprints_only(tmp_path, masters, monkeypatch):
    manifest, files = rebuild(tmp_path, PARTIAL, masters)
    assert manifest['status'] == 'partial_approved'
    assert set(files) == {'machine_solder', 'hand_solder'}
    report = cad.package_libraries(tmp_path / 'parts', tmp_path / 'package')
    assert report == {'assets': 2, 'parts': 1, 'needs_review': 0}
    monkeypatch.setitem(decisions()[PARTIAL], 'asset_digest', '0' * 64)
    changed, _ = rebuild(tmp_path, PARTIAL, masters)
    assert changed['status'] == 'needs_review'


def test_all_local_masters_match_the_generator():
    generated = dict(mounting_holes.masters())
    assert len(generated) == 34
    for path, content in generated.items():
        assert path.read_text(encoding='utf8') == content


def test_configurable_gate_preserves_pinout(tmp_path, masters):
    key = 'electronic_ic_logic_configurable_multi_function_gate_sot_23_6_texas_instruments_sn74lvc1g57dbvr'
    assert key not in decisions()
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for u in cad.sx.children(sym, 'symbol') for p in cad.sx.children(u, 'pin')}
    assert pins == {'1': ('IN1', 'input'), '2': ('GND', 'power_in'), '3': ('IN0', 'input'),
                    '4': ('Y', 'output'), '5': ('VCC', 'power_in'), '6': ('IN2', 'input')}
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set('123456')
    assert {p[1] for p in cad.sx.children(files['hand_solder'], 'pad')} == set('123456')


def test_cd4016_switch_units_and_review_guard(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_logic_quad_bilateral_analog_switch_soic_14_texas_instruments_cd4016bm96'
    row = reviewed_masters()[key]
    records = {key: {}}
    apply_reviewed_masters(records)
    assert records[key]['kicad_cd4016bm96_review_verified'] is True
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    units = [{cad.sx.value(p, 'number'): p[1] for p in cad.sx.children(unit, 'pin')}
             for unit in cad.sx.children(sym, 'symbol')]
    assert units == [{'1': 'passive', '2': 'passive', '13': 'input'},
                     {'3': 'passive', '4': 'passive', '5': 'input'},
                     {'6': 'input', '8': 'passive', '9': 'passive'},
                     {'10': 'passive', '11': 'passive', '12': 'input'},
                     {'7': 'power_in', '14': 'power_in'}, {}]
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set(map(str, range(1, 15)))
    monkeypatch.setitem(row, 'machine_solder', 'Package_SO:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_cd4016bm96_review_verified' not in changed[key]


def test_open_drain_xnor_preserves_electrical_types_and_approved_footprints(tmp_path, masters):
    key = 'electronic_ic_logic_quad_2_input_xnor_gate_open_drain_soic_14_texas_instruments_sn74hc266dr'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    assert set(files) == {'symbol', 'machine_solder', 'hand_solder'}
    sym, = cad.sx.children(files['symbol'], 'symbol')
    units = [{cad.sx.value(p, 'number'): p[1] for p in cad.sx.children(unit, 'pin')}
             for unit in cad.sx.children(sym, 'symbol')]
    assert units == [{}, {'7': 'power_in', '14': 'power_in'},
                     {'1': 'input', '2': 'input', '3': 'open_collector'},
                     {'4': 'open_collector', '5': 'input', '6': 'input'},
                     {'8': 'input', '9': 'input', '10': 'open_collector'},
                     {'11': 'open_collector', '12': 'input', '13': 'input'}]
    for variant in ('machine_solder', 'hand_solder'):
        assert {p[1] for p in cad.sx.children(files[variant], 'pad')} == set(map(str, range(1, 15)))


@pytest.mark.parametrize('key,expected', [
    ('electronic_ic_logic_dual_4_channel_analog_multiplexer_demultiplexer_soic_16_texas_instruments_cd4052bm96',
     {'1': 'Y0', '3': 'Y', '9': 'B', '10': 'A', '12': 'X0', '13': 'X'}),
    ('electronic_ic_logic_triple_2_channel_analog_multiplexer_demultiplexer_soic_16_texas_instruments_cd4053bm96',
     {'1': 'Y1', '2': 'Y0', '9': 'C', '10': 'B', '11': 'A', '12': 'X0', '13': 'X1', '14': 'X'}),
])
def test_analog_multiplexers_preserve_channel_mapping(tmp_path, masters, key, expected):
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert {number: pins[number][0] for number in expected} == expected
    assert pins['6'] == ('Inh', 'input')
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set(map(str, range(1, 17)))


def test_quad_differential_driver_preserves_enables_and_outputs(tmp_path, masters):
    key = 'electronic_ic_interface_quad_differential_line_driver_soic_16_texas_instruments_am26ls31cdr'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins['4'] == ('G', 'input')
    assert pins['12'] == ('~{G}', 'input')
    for number, name in [('2', '1Y'), ('3', '1Z'), ('6', '2Y'), ('5', '2Z'),
                         ('10', '3Y'), ('11', '3Z'), ('14', '4Y'), ('13', '4Z')]:
        assert pins[number] == (name, 'tri_state')
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set(map(str, range(1, 17)))


@pytest.mark.parametrize('key', [
    'electronic_ic_interface_quad_differential_line_receiver_soic_16_texas_instruments_am26ls32acdr',
    'electronic_ic_interface_quad_lvds_line_receiver_soic_16_texas_instruments_ds90lv032atmx_nopb',
])
def test_quad_receivers_preserve_input_polarity_and_enables(tmp_path, masters, key):
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    for number, name in [('1', '1B'), ('2', '1A'), ('7', '2B'), ('6', '2A'),
                         ('9', '3B'), ('10', '3A'), ('15', '4B'), ('14', '4A')]:
        assert pins[number] == (name, 'input')
    assert pins['4'] == ('G', 'input')
    assert pins['12'] == ('~{G}', 'input')
    for number in ('3', '5', '11', '13'):
        assert pins[number][1] == 'tri_state'
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set(map(str, range(1, 17)))


def test_tl594_feedback_type_and_review_guard(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_power_management_pwm_controller_soic_16_texas_instruments_tl594cdr'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins['3'] == ('FB', 'input')
    assert pins['13'] == ('OUTCTRL', 'input')
    assert pins['14'] == ('REF', 'power_out')
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set(map(str, range(1, 17)))
    row = reviewed_masters()[key]
    monkeypatch.setitem(row, 'machine_solder', 'Package_SO:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_tl594cdr_review_verified' not in changed[key]
    assert 'kicad_pin_electrical_types' not in changed[key]


@pytest.mark.parametrize(('manufacturer', 'suffix'), [
    ('texas_instruments', 'ucc2802dtr'), ('texas_instruments', 'ucc38c40dr'),
    ('onsemi', 'uc2842bd1r2g'), ('onsemi', 'uc3842bd1r2g'), ('onsemi', 'uc3844bd1r2g'),
])
def test_current_mode_soic8_courtyard_and_comp_output(tmp_path, masters, monkeypatch, manufacturer, suffix):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_power_management_current_mode_pwm_controller_soic_8_' + manufacturer + '_' + suffix
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == dict(zip(map(str, range(1, 9)), [
        ('COMP', 'output'), ('FB', 'input'), ('CS', 'input'), ('RC', 'passive'),
        ('GND', 'power_in'), ('OUT', 'output'), ('VCC', 'power_in'), ('VREF', 'power_out')]))
    path = masters.footprint_path('Package_SO:SOIC-8_3.9x4.9mm_P1.27mm')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    footprint = files['machine_solder']
    assert [cad.sx.dumps(p) for p in cad.sx.children(footprint, 'pad')] == [
        cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    courtyard, = [item for item in cad.sx.children(footprint, 'fp_rect')
                  if cad.sx.value(item, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(courtyard, 'start')[1:])) == [-3.7, -2.9]
    assert list(map(float, cad.sx.child(courtyard, 'end')[1:])) == [3.7, 2.9]
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2.0')
    with pytest.raises(ValueError, match='pad geometry'):
        cad.ti_d8_courtyard(master)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Regulator_Controller:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_pin_electrical_types' not in changed[key]
    assert 'kicad_land_pattern' not in changed[key]


@pytest.mark.parametrize('kind,suffix,symbol', [
    ('n_channel_enhancement_mode_30_volt_13_amp', 'irf7413trpbf', 'Transistor_FET:IRF8721PBF-1'),
    ('n_channel_enhancement_mode_30_volt_20_amp', 'irf7832trpbf', 'Transistor_FET:IRF8721PBF-1'),
    ('p_channel_enhancement_mode_20_volt_6_7_amp', 'irf7404trpbf', 'Transistor_FET:IRF7404'),
    ('p_channel_enhancement_mode_30_volt_10_amp', 'irf7416trpbf', 'Transistor_FET:IRF7404'),
])
def test_infineon_so8_mosfet_numbering_and_polarity(tmp_path, masters, monkeypatch, kind, suffix, symbol):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_transistor_so_8_mosfet_' + kind + '_infineon_technologies_' + suffix
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    asset, = [a for a in manifest['assets'] if a['kind'] == 'symbol']
    assert asset['source'] == symbol
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    names = ['S', 'S', 'S', 'G', 'D', 'D', 'D', 'D']
    assert pins == {str(i): (name, 'input' if i == 4 and kind.startswith('n_') else 'passive')
                    for i, name in enumerate(names, 1)}
    master = cad.sx.parse(masters.footprint_path('Package_SO:SOIC-8_3.9x4.9mm_P1.27mm').read_text(encoding='utf8'))
    fp = files['machine_solder']
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, 'pad')] == [cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-3.7, -3.0]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [3.7, 3.0]
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Transistor_FET:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_land_pattern' not in changed[key]
    assert 'kicad_so8_mosfet_review_verified' not in changed[key]


@pytest.mark.parametrize('suffix', ['ir21531strpbf', 'irs2153dstrpbf'])
def test_infineon_self_oscillating_drivers_and_courtyard(tmp_path, masters, monkeypatch, suffix):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_driver_self_oscillating_half_bridge_driver_soic_8_infineon_' + suffix
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    names = ['VCC', 'RT', 'CT', 'COM', 'LO', 'VS', 'HO', 'VB']
    types = ['power_in', 'passive', 'passive', 'power_in', 'output', 'passive', 'output', 'passive']
    assert pins == {str(i): (name, types[i-1]) for i, name in enumerate(names, 1)}
    master = cad.sx.parse(masters.footprint_path('Package_SO:SOIC-8_3.9x4.9mm_P1.27mm').read_text(encoding='utf8'))
    fp = files['machine_solder']
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, 'pad')] == [cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-3.7, -3.0]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [3.7, 3.0]
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2')
    with pytest.raises(ValueError, match='pad geometry'):
        cad.infineon_ms012aa_courtyard(master)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Driver_FET:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_land_pattern' not in changed[key]


def test_hef4060_manufacturer_counter_stages_and_oscillator(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_logic_14_stage_binary_ripple_counter_oscillator_soic_16_nexperia_hef4060bt_653'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1], p[2])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    names = ['Q11', 'Q12', 'Q13', 'Q5', 'Q4', 'Q6', 'Q3', 'VSS', 'CEXT', 'REXT', 'RS', 'MR', 'Q8', 'Q7', 'Q9', 'VDD']
    types = ['output'] * 7 + ['power_in', 'output', 'output', 'input', 'input'] + ['output'] * 3 + ['power_in']
    shapes = ['line'] * 10 + ['inverted_clock'] + ['line'] * 5
    assert pins == {str(i): (n, types[i-1], shapes[i-1]) for i, n in enumerate(names, 1)}
    fp = files['machine_solder']
    master = cad.sx.parse(masters.footprint_path('Package_SO:SOIC-16_3.9x9.9mm_P1.27mm').read_text(encoding='utf8'))
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, 'pad')] == [cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-3.7, -5.4]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [3.7, 5.4]
    original = masters.symbol('4xxx:4060')
    pin = next(p for unit in cad.sx.children(original, 'symbol') for p in cad.sx.children(unit, 'pin') if cad.sx.value(p, 'number') == '9')
    pin[2] = cad.sx.Atom('line')
    with pytest.raises(ValueError, match='master pinout and shapes'):
        cad.nexperia_hef4060_symbol(original)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', '4xxx:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_symbol_variant' not in changed[key]
    assert 'kicad_nexperia_so16_logic_verified' not in changed[key]


@pytest.mark.parametrize("key,names,types", [
    (
        "electronic_ic_logic_triple_2_channel_analog_multiplexer_demultiplexer_soic_16_nexperia_hef4053bt_653",
        ["Y1", "Y0", "Z1", "Z", "Z0", "Inh", "VEE", "VSS", "C", "B", "A", "X0", "X1", "X", "Y", "VDD"],
        ["passive"] * 5 + ["input", "power_in", "power_in", "input", "input", "input"] + ["passive"] * 4 + ["power_in"],
    ),
    (
        "electronic_ic_logic_serial_in_parallel_out_shift_register_latched_tri_state_soic_16_nexperia_74hc4094d_653",
        ["STR", "D", "CP", "QP0", "QP1", "QP2", "QP3", "V_{SS}", "QS1", "QS2", "QP7", "QP6", "QP5", "QP4", "OE", "V_{DD}"],
        ["input"] * 3 + ["tri_state"] * 4 + ["power_in", "output", "output"] + ["tri_state"] * 4 + ["input", "power_in"],
    ),
])
def test_nexperia_analog_switch_and_shift_register(tmp_path, masters, monkeypatch, key, names, types):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest["status"] == "complete"
    sym, = cad.sx.children(files["symbol"], "symbol")
    pins = {cad.sx.value(p, "number"): (cad.sx.value(p, "name"), p[1])
            for unit in cad.sx.children(sym, "symbol") for p in cad.sx.children(unit, "pin")}
    assert pins == {str(i): (name, types[i - 1]) for i, name in enumerate(names, 1)}
    master = cad.sx.parse(masters.footprint_path("Package_SO:SOIC-16_3.9x9.9mm_P1.27mm").read_text(encoding="utf8"))
    fp = files["machine_solder"]
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, "pad")] == [cad.sx.dumps(p) for p in cad.sx.children(master, "pad")]
    rect, = [x for x in cad.sx.children(fp, "fp_rect") if cad.sx.value(x, "layer") == "F.CrtYd"]
    assert list(map(float, cad.sx.child(rect, "start")[1:])) == [-3.7, -5.4]
    assert list(map(float, cad.sx.child(rect, "end")[1:])) == [3.7, 5.4]
    monkeypatch.setitem(reviewed_masters()[key], "symbol", "4xxx:other")
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert "kicad_land_pattern" not in changed[key]
    assert "kicad_nexperia_so16_logic_verified" not in changed[key]


def test_hef4021_shift_register_and_review_guard(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_logic_parallel_in_serial_out_shift_register_soic_16_nexperia_hef4021bt_653'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    names = ['D7', 'Q5', 'Q7', 'D3', 'D2', 'D1', 'D0', 'VSS', 'PL', 'CP', 'DS', 'Q6', 'D4', 'D5', 'D6', 'VDD']
    assert pins == {str(i): (name, 'power_in' if i in (8, 16) else 'output' if i in (2, 3, 12) else 'input')
                    for i, name in enumerate(names, 1)}
    path = masters.footprint_path('Package_SO:SOIC-16_3.9x9.9mm_P1.27mm')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    fp = files['machine_solder']
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, 'pad')] == [cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-3.7, -5.4]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [3.7, 5.4]
    monkeypatch.setitem(reviewed_masters()[key], 'machine_solder', 'Package_SO:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_land_pattern' not in changed[key]
    assert 'kicad_nexperia_so16_logic_verified' not in changed[key]


def test_hef4027_flipflops_and_sot109_courtyard(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_logic_dual_jk_flip_flop_set_reset_soic_16_nexperia_hef4027bt_653'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    units = cad.sx.children(sym, 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1], p[2])
            for unit in units for p in cad.sx.children(unit, 'pin')}
    names = ['Q', '~{Q}', 'C', 'R', 'K', 'J', 'S', 'VSS', 'S', 'J', 'K', 'R', 'C', '~{Q}', 'Q', 'VDD']
    assert pins == {str(i): (name, 'power_in' if i in (8, 16) else 'output' if i in (1, 2, 14, 15) else 'input',
                             'clock' if i in (3, 13) else 'line') for i, name in enumerate(names, 1)}
    groups = [{cad.sx.value(p, 'number') for p in cad.sx.children(unit, 'pin')} for unit in units]
    assert set(map(str, range(1, 8))) in groups and set(map(str, range(9, 16))) in groups
    path = masters.footprint_path('Package_SO:SOIC-16_3.9x9.9mm_P1.27mm')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    fp = files['machine_solder']
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, 'pad')] == [cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-3.7, -5.4]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [3.7, 5.4]
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2')
    with pytest.raises(ValueError, match='pad geometry'):
        cad.nexperia_sot109_courtyard(master)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', '4xxx:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_land_pattern' not in changed[key]
    assert 'kicad_nexperia_so16_logic_verified' not in changed[key]


def test_sn74cbtd3384_switch_pins_and_pw_courtyard(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_logic_10_bit_fet_bus_switch_tssop_24_texas_instruments_sn74cbtd3384pwr'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    names = ['~{1OE}', '1B1', '1A1', '1A2', '1B2', '1B3', '1A3', '1A4', '1B4', '1B5', '1A5', 'GND',
             '~{2OE}', '2A1', '2B1', '2B2', '2A2', '2A3', '2B3', '2B4', '2A4', '2A5', '2B5', 'VCC']
    assert pins == {str(i): (name, 'input' if i in (1, 13) else 'power_in' if i in (12, 24) else 'passive')
                    for i, name in enumerate(names, 1)}
    path = masters.footprint_path('Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    fp = files['machine_solder']
    assert [cad.sx.dumps(p) for p in cad.sx.children(fp, 'pad')] == [cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    rect, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(rect, 'start')[1:])) == [-3.85, -4.35]
    assert list(map(float, cad.sx.child(rect, 'end')[1:])) == [3.85, 4.35]
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('1.5')
    with pytest.raises(ValueError, match='pad geometry'):
        cad.ti_pw24_courtyard(master)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', '74xx:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_land_pattern' not in changed[key]
    assert 'kicad_pin_electrical_types' not in changed[key]


def test_bcm857bs_matched_pnp_and_manufacturer_lands(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_transistor_sot_363_6_bipolar_pnp_dual_matched_pair_45_volt_100_milliamp_diodes_incorporated_bcm857bs_7_f'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == {'1': ('E1', 'passive'), '2': ('B1', 'input'), '3': ('C2', 'passive'),
                    '4': ('E2', 'passive'), '5': ('B2', 'input'), '6': ('C1', 'passive')}
    fp = files['machine_solder']
    pads = cad.sx.children(fp, 'pad')
    assert {p[1] for p in pads} == set(map(str, range(1, 7)))
    assert all(p[3] == 'rect' and list(map(float, cad.sx.child(p, 'size')[1:])) == [.6, .42]
               and abs(float(cad.sx.child(p, 'at')[1])) == .95 for p in pads)
    courtyard, = [x for x in cad.sx.children(fp, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(courtyard, 'start')[1:])) == [-1.5, -1.35]
    assert list(map(float, cad.sx.child(courtyard, 'end')[1:])) == [1.5, 1.35]
    path = masters.footprint_path('Package_TO_SOT_SMD:SOT-363_SC-70-6')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('1.1')
    with pytest.raises(ValueError, match='pad geometry'):
        cad.diodes_bcm857bs_land_pattern(master)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Transistor_BJT:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_land_pattern' not in changed[key]


def test_tl494cn_pdip_holes_and_review_guard(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_power_management_pwm_control_circuit_dip_16_texas_instruments_tl494cn'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins['3'] == ('FB', 'input')
    assert pins['14'] == ('REF', 'power_out')
    pads = cad.sx.children(files['machine_solder'], 'pad')
    assert {p[1] for p in pads} == set(map(str, range(1, 17)))
    path = masters.footprint_path('Package_DIP:DIP-16_W7.62mm')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    assert pads == cad.sx.children(master, 'pad') == cad.sx.children(files['hand_solder'], 'pad')
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Regulator_Controller:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_tl494cn_review_verified' not in changed[key]
    assert 'kicad_land_pattern' not in changed[key]


def test_uc3854_dw16_courtyard_and_review_guard(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_power_management_power_factor_correction_controller_soic_16_texas_instruments_uc3854dwtr'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == dict(zip(map(str, range(1, 17)), [
        ('GND', 'power_in'), ('PKLMT', 'input'), ('CAOUT', 'output'), ('ISENSE', 'input'),
        ('MULTOUT', 'passive'), ('IAC', 'input'), ('VAOUT', 'output'), ('VRMS', 'input'),
        ('VREF', 'output'), ('ENA', 'input'), ('VSENSE', 'input'), ('RSET', 'passive'),
        ('SS', 'passive'), ('CT', 'passive'), ('VCC', 'power_in'), ('GTDRV', 'output')]))
    master_path = masters.footprint_path('Package_SO:SOIC-16W_7.5x10.3mm_P1.27mm')
    master = cad.sx.parse(master_path.read_text(encoding='utf8'))
    footprint = files['machine_solder']
    assert [cad.sx.dumps(p) for p in cad.sx.children(footprint, 'pad')] == [
        cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    courtyard, = [item for item in cad.sx.children(footprint, 'fp_rect')
                  if cad.sx.value(item, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(courtyard, 'start')[1:])) == [-5.95, -5.65]
    assert list(map(float, cad.sx.child(courtyard, 'end')[1:])) == [5.95, 5.65]
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2.5')
    with pytest.raises(ValueError, match='pad geometry'):
        cad.ti_dw_courtyard(master, 16)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', 'Regulator_Controller:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_power_review_verified' not in changed[key]
    assert 'kicad_land_pattern' not in changed[key]


def test_cd4067_channel_mapping_and_widened_dw_courtyard(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_logic_16_channel_analog_multiplexer_soic_24_300mil_texas_instruments_cd4067bm96'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins == dict(zip(map(str, range(1, 25)), [
        ('Z', 'passive'), ('Y7', 'passive'), ('Y6', 'passive'), ('Y5', 'passive'),
        ('Y4', 'passive'), ('Y3', 'passive'), ('Y2', 'passive'), ('Y1', 'passive'),
        ('Y0', 'passive'), ('A0', 'input'), ('A1', 'input'), ('VSS', 'power_in'),
        ('A3', 'input'), ('A2', 'input'), ('~{E}', 'input'), ('Y15', 'passive'),
        ('Y14', 'passive'), ('Y13', 'passive'), ('Y12', 'passive'), ('Y11', 'passive'),
        ('Y10', 'passive'), ('Y9', 'passive'), ('Y8', 'passive'), ('VDD', 'power_in')]))
    master_path = masters.footprint_path('Package_SO:SOIC-24W_7.5x15.4mm_P1.27mm')
    master = cad.sx.parse(master_path.read_text(encoding='utf8'))
    footprint = files['machine_solder']
    assert [cad.sx.dumps(p) for p in cad.sx.children(footprint, 'pad')] == [
        cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    courtyard, = [item for item in cad.sx.children(footprint, 'fp_rect')
                  if cad.sx.value(item, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(courtyard, 'start')[1:])) == [-5.95, -8.2]
    assert list(map(float, cad.sx.child(courtyard, 'end')[1:])) == [5.95, 8.2]
    cad.sx.child(cad.sx.children(master, 'pad')[0], 'size')[1] = cad.sx.Atom('2.5')
    with pytest.raises(ValueError, match='pad geometry'):
        cad.ti_dw24_courtyard(master)
    master = cad.sx.parse(master_path.read_text(encoding='utf8'))
    line = next(item for item in cad.sx.children(master, 'fp_line')
                if cad.sx.value(item, 'layer') == 'F.CrtYd')
    cad.sx.child(line, 'start')[1] = cad.sx.Atom('-6.5')
    with pytest.raises(ValueError, match='stepped courtyard'):
        cad.ti_dw24_courtyard(master)
    row = reviewed_masters()[key]
    monkeypatch.setitem(row, 'machine_solder', 'Package_SO:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_cd4067_review_verified' not in changed[key]
    assert 'kicad_land_pattern' not in changed[key]


def test_cd74hc4514_latch_and_decoder_mapping(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_logic_4_to_16_line_decoder_demultiplexer_latched_soic_24_300mil_texas_instruments_cd74hc4514m96'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1], p[2])
            for unit in cad.sx.children(sym, 'symbol') for p in cad.sx.children(unit, 'pin')}
    assert pins['1'] == ('EL', 'input', 'line')
    assert pins['23'] == ('~{EN}', 'input', 'line')
    expected_outputs = {4: 7, 5: 6, 6: 5, 7: 4, 8: 3, 9: 1, 10: 2, 11: 0,
                        13: 13, 14: 12, 15: 15, 16: 14, 17: 9, 18: 8, 19: 11, 20: 10}
    for number, channel in expected_outputs.items():
        assert pins[str(number)] == (f'Q{channel}', 'output', 'line')
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set(map(str, range(1, 25)))
    courtyard, = [item for item in cad.sx.children(files['machine_solder'], 'fp_rect')
                  if cad.sx.value(item, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(courtyard, 'end')[1:])) == [5.95, 8.2]
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', '4xxx_IEEE:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_remaining_logic_verified' not in changed[key]
    assert 'kicad_land_pattern' not in changed[key]


def test_sn74cbt3244_independent_banks_and_dw20_courtyard(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_logic_octal_fet_bus_switch_soic_20_300mil_texas_instruments_sn74cbt3244dwr'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): p for unit in cad.sx.children(sym, 'symbol')
            for p in cad.sx.children(unit, 'pin')}
    expected = [('1~{OE}', 'input'), ('1A1', 'passive'), ('2B4', 'passive'),
                ('1A2', 'passive'), ('2B3', 'passive'), ('1A3', 'passive'),
                ('2B2', 'passive'), ('1A4', 'passive'), ('2B1', 'passive'),
                ('GND', 'power_in'), ('2A1', 'passive'), ('1B4', 'passive'),
                ('2A2', 'passive'), ('1B3', 'passive'), ('2A3', 'passive'),
                ('1B2', 'passive'), ('2A4', 'passive'), ('1B1', 'passive'),
                ('2~{OE}', 'input'), ('VCC', 'power_in')]
    assert {number: (cad.sx.value(pin, 'name'), pin[1]) for number, pin in pins.items()} == dict(
        zip(map(str, range(1, 21)), expected))
    by_name = {cad.sx.value(pin, 'name'): pin for pin in pins.values()}
    for bank in (1, 2):
        for channel in range(1, 5):
            a, b = (by_name[f'{bank}{side}{channel}'] for side in ('A', 'B'))
            assert float(cad.sx.child(a, 'at')[2]) == float(cad.sx.child(b, 'at')[2])
    assert cad.sx.child(pins['1'], 'at')[2] != cad.sx.child(pins['19'], 'at')[2]
    value, = [p for p in cad.sx.children(sym, 'property') if p[1] == 'Value']
    assert float(cad.sx.child(value, 'at')[2]) < float(cad.sx.child(pins['10'], 'at')[2]) - 2
    path = masters.footprint_path('Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    assert [cad.sx.dumps(p) for p in cad.sx.children(files['machine_solder'], 'pad')] == [
        cad.sx.dumps(p) for p in cad.sx.children(master, 'pad')]
    courtyard, = [item for item in cad.sx.children(files['machine_solder'], 'fp_rect')
                  if cad.sx.value(item, 'layer') == 'F.CrtYd']
    assert list(map(float, cad.sx.child(courtyard, 'start')[1:])) == [-5.95, -6.9]
    assert list(map(float, cad.sx.child(courtyard, 'end')[1:])) == [5.95, 6.9]
    source = copy.deepcopy(masters.symbol('74xx:74CBTLV3861'))
    unit, = [u for u in cad.sx.children(source, 'symbol') if cad.sx.children(u, 'pin')]
    cad.sx.child(cad.sx.children(unit, 'pin')[0], 'number')[1] = cad.sx.q('99')
    with pytest.raises(ValueError, match='master pinout'):
        cad.ti_sn74cbt3244_symbol(source)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', '74xx:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_ti_bus_switch_verified' not in changed[key]
    assert 'kicad_symbol_variant' not in changed[key]


def test_tpic6b595_open_drains_and_corroborated_clock_pin(tmp_path, masters, monkeypatch):
    from working_oomp_populate_kicad_reviewed import apply_reviewed_masters
    key = 'electronic_ic_logic_power_logic_octal_shift_register_driver_soic_20_300mil_texas_instruments_tpic6b595dwr'
    manifest, files = rebuild(tmp_path, key, masters)
    assert manifest['status'] == 'complete'
    sym, = cad.sx.children(files['symbol'], 'symbol')
    pins = {cad.sx.value(p, 'number'): p for unit in cad.sx.children(sym, 'symbol')
            for p in cad.sx.children(unit, 'pin')}
    expected = [('NC', 'no_connect'), ('VCC', 'power_in'), ('SER_IN', 'input'),
                ('DRAIN0', 'open_collector'), ('DRAIN1', 'open_collector'),
                ('DRAIN2', 'open_collector'), ('DRAIN3', 'open_collector'),
                ('~{SRCLR}', 'input'), ('~{G}', 'input'), ('GND', 'power_in'),
                ('GND', 'power_in'), ('RCK', 'input'), ('SRCK', 'input'),
                ('DRAIN4', 'open_collector'), ('DRAIN5', 'open_collector'),
                ('DRAIN6', 'open_collector'), ('DRAIN7', 'open_collector'),
                ('SER_OUT', 'output'), ('GND', 'power_in'), ('NC', 'no_connect')]
    assert {number: (cad.sx.value(pin, 'name'), pin[1]) for number, pin in pins.items()} == dict(
        zip(map(str, range(1, 21)), expected))
    assert len({cad.sx.child(pins[n], 'at')[1] for n in ('10', '11', '19')}) == 3
    value, = [p for p in cad.sx.children(sym, 'property') if p[1] == 'Value']
    assert float(cad.sx.child(value, 'at')[2]) < float(cad.sx.child(pins['10'], 'at')[2]) - 2
    assert {p[1] for p in cad.sx.children(files['machine_solder'], 'pad')} == set(map(str, range(1, 21)))
    source = copy.deepcopy(masters.symbol('74xx:74HC595'))
    unit, = [u for u in cad.sx.children(source, 'symbol') if cad.sx.children(u, 'pin')]
    cad.sx.child(cad.sx.children(unit, 'pin')[0], 'name')[1] = cad.sx.q('changed')
    with pytest.raises(ValueError, match='master pinout'):
        cad.ti_tpic6b595_symbol(source)
    monkeypatch.setitem(reviewed_masters()[key], 'symbol', '74xx:other')
    changed = {key: {}}
    apply_reviewed_masters(changed)
    assert 'kicad_remaining_logic_verified' not in changed[key]
    assert 'kicad_symbol_variant' not in changed[key]
