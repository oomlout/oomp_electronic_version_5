"""Exercise post-B1 CAD releases against independent tables and the live registry."""
import json
import pytest

from kicad_agents import cad_review as review, cad_retry, cad_batches, kicad_sexpr as sx
from working_oomp_populate_kicad_reviewed import reviewed_masters, verify_ordered_masters
from working_oomp_populate_kicad_decisions import (
    PASSIVE_CONTACTS, SCHEMATIC_ONLY, SYMBOL_RECIPES, apply_decision, decisions, partial_matches,
)


@pytest.mark.parametrize('suffix, labels, types, pitch, x, size', [
    ('skr_k', '1 2', 'pp', 0, 2.1, (.8, 2.0)),
    ('ir2136strpbf',
     'VCC ~{HIN1} ~{HIN2} ~{HIN3} ~{LIN1} ~{LIN2} ~{LIN3} ~{FAULT} ITRIP EN RCIN VSS COM '
     'LO3 LO2 LO1 DNU VS3 HO3 VB3 DNU VS2 HO2 VB2 DNU VS1 HO1 VB1',
     'viiiiiiciipvv' 'ooo' 'nvovnvovnvov', 1.27, 4.65, (2.05, .60)),
    ('srv054pt7', 'IO1 VN IO2 IO3 VP IO4', 'pppppp', .9398, 1.1938, (.9906, .7112)),
    ('ch340e', 'UD+ UD- GND ~{RTS} ~{CTS} TNOW VCC TXD RXD V3', 'bbvoiovoip', .50, 2.10, (1.50, .35)),
    ('cy8cmbr3102', 'SCL CMOD VCC/VREG VDD VSS CS1/PS1/GPO0/SH CS0/PS0/AXRES SDA',
     'bppvvbib', 1.27, 2.80, (1.75, .65)),
    ('w25q16jvuxiq', '~{CS} DO/IO1 ~{WP}/IO2 GND DI/IO0 CLK ~{HOLD}/IO3 VCC',
     'ibbvbibv', .50, 1.30, (.90, .32)),
    ('mt29f1g01abafdwb', '~{CS} SO/IO1 ~{WP}/IO2 VSS SI/IO0 SCK ~{HOLD}/IO3 VCC',
     'ibbvbibv', 1.27, 3.80, (.90, .65)),
    ('ina228', 'A1 A0 ALERT SDA SCL VS GND VBUS IN- IN+', 'iicbivviii', .5, 2.2, (1.45, .30)),
    ('pca9554pw', 'A0 A1 A2 P0 P1 P2 P3 GND P4 P5 P6 P7 ~{INT} SCL SDA VCC',
     'iiibbbbvbbbbcibv', .65, 2.9, (1.50, .45)),
    ('acs712', 'IP+ IP+ IP- IP- GND FILTER VIOUT VCC', 'ppppvpov', 1.27, 2.8, (1.75, .65)),
    ('mmbt4403', 'B E C', 'ipp', .95, .975, (.95, .56)),
    ('uln2003afwg', 'I1 I2 I3 I4 I5 I6 I7 GND COM O7 O6 O5 O4 O3 O2 O1',
     'iiiiiiivpccccccc', 1.27, 2.60, (1.90, .94)),
    ('hef4014bt', 'P7 O5 O7 P3 P2 P1 P0 VSS PE CP DS O6 P4 P5 P6 VDD',
     'iooiiiiviiioiiiv', 1.27, 2.475, (1.95, .60)),
    ('mmdt3906dw', 'E1 B1 C2 E2 B2 C1', 'pippip', .65, .8375, (1.025, .35)),
    ('sn65lvds32dr', '1B 1A 1Y G 2Y 2A 2B GND 3B 3A 3Y ~{G} 4Y 4A 4B VCC',
     'iititiiviititiiv', 1.27, 2.70, (1.55, .60)),
    ('sn74alvc16244adggrg4',
     '~{1OE} 1Y1 1Y2 GND 1Y3 1Y4 VCC 2Y1 2Y2 GND 2Y3 2Y4 3Y1 3Y2 GND 3Y3 3Y4 VCC 4Y1 4Y2 GND 4Y3 4Y4 ~{4OE} '
     '~{3OE} 4A4 4A3 GND 4A2 4A1 VCC 3A4 3A3 GND 3A2 3A1 2A4 2A3 GND 2A2 2A1 VCC 1A4 1A3 GND 1A2 1A1 ~{2OE}',
     'ittvttvttvtt' 'ttvttvttvtti' 'iiiviiviivii' 'iiviiviiviii', .5, 3.75, (1.5, .30)),
    ('sn74lvcr162245dggr',
     '1DIR 1B1 1B2 GND 1B3 1B4 VCC 1B5 1B6 GND 1B7 1B8 2B1 2B2 GND 2B3 2B4 VCC 2B5 2B6 GND 2B7 2B8 2DIR '
     '~{2OE} 2A8 2A7 GND 2A6 2A5 VCC 2A4 2A3 GND 2A2 2A1 1A8 1A7 GND 1A6 1A5 VCC 1A4 1A3 GND 1A2 1A1 ~{1OE}',
     'ibbvbbvbbpbb' 'bbpbbpbbpbbi' 'ibbpbbpbbpbb' 'bbpbbpbbpbbi', .5, 3.75, (1.5, .30)),
    ('sn74lvch16245adlr',
     '1DIR 1B1 1B2 GND 1B3 1B4 VCC 1B5 1B6 GND 1B7 1B8 2B1 2B2 GND 2B3 2B4 VCC 2B5 2B6 GND 2B7 2B8 2DIR '
     '~{2OE} 2A8 2A7 GND 2A6 2A5 VCC 2A4 2A3 GND 2A2 2A1 1A8 1A7 GND 1A6 1A5 VCC 1A4 1A3 GND 1A2 1A1 ~{1OE}',
     'ibbvbbvbbpbb' 'bbpbbpbbpbbi' 'ibbpbbpbbpbb' 'bbpbbpbbpbbi', .635, 4.70, (1.20, .40)),
])
def test_release(suffix, labels, types, pitch, x, size):
    key, = [k for k in reviewed_masters() if k.endswith('_' + suffix)]
    part = review.load_yaml(review.ROOT / 'parts_source' / key / 'working.yaml')
    selected = part['kicad']
    verify_ordered_masters(key, part, selected)
    with pytest.raises(ValueError):
        verify_ordered_masters(key, dict(part, part_number_lcsc='C0'), selected)
    for changes in [dict(allow_project_fallback=True), dict(machine_solder='Device:R'), dict(symbol='Device:R')]:
        with pytest.raises(ValueError):
            verify_ordered_masters(key, part, dict(selected, **changes))
    out = review.ROOT / 'parts' / key / 'data/kicad'
    assets = {a['kind']: sx.parse((out / a['file']).read_text('utf8'))
              for a in json.loads((out / 'manifest.json').read_bytes())['assets']}
    symbol, = sx.children(assets['symbol'], 'symbol')
    pins = {int(sx.value(p, 'number')): (sx.value(p, 'name'), p[1])
            for unit in sx.children(symbol, 'symbol') for p in sx.children(unit, 'pin')}
    kinds = dict(i='input', p='passive', b='bidirectional', o='output', v='power_in', c='open_collector',
                 t='tri_state', n='no_connect')
    assert pins == dict(enumerate(zip(labels.split(), map(kinds.get, types), strict=True), 1))
    pads = sx.children(assets['machine_solder'], 'pad')
    assert sorted(int(p[1]) for p in pads) == sorted(pins)
    for pad in pads:
        n = int(pad[1])
        if suffix == 'mmbt4403':
            expected = {1: (-x, -pitch), 2: (-x, pitch), 3: (x, 0)}[n]
        else:
            index = min(n - 1, len(pads) - n)
            expected = (-x if n <= len(pads) // 2 else x, pitch * (index - (len(pads) / 2 - 1) / 2))
        assert tuple(map(float, sx.child(pad, 'at')[1:3])) == pytest.approx(expected)
        assert tuple(map(float, sx.child(pad, 'size')[1:3])) == pytest.approx(size)


@pytest.mark.parametrize('suffix,labels,coords,size,drill', [
    ('friendly_fuse_clip_socket', 'Pin_1', [(1, -2.4, 0), (1, 2.4, 0)], (2.8, 2.8), 1.8),
    ('1010rgbc', 'DOUT VDD GND DIN', [(1, -.425, -.425), (2, .425, -.425),
                                       (3, -.425, .425), (4, .425, .425)], (.45, .45), None),
    ('sk6812mini_e', 'VSS DIN VDD DOUT', [(1, -2.725, .75), (2, -2.725, -.75),
                                          (3, 2.725, -.75), (4, 2.725, .75)], (1.35, .82), None),
    ('el817_b_f', ['', '', '', ''], [(1, 0, 0), (2, 0, 2.54), (3, 7.62, 2.54), (4, 7.62, 0)], (1.6, 1.6), .8),
    ('gt_tc026x_hxxx_lx', '1 2', [(1, -1.875, -1), (1, 1.875, -1), (2, -1.875, 1), (2, 1.875, 1)],
     (1.25, .7), None),
    ('lbmf1608t100k', '1 2', [(1, -.7, 0), (2, .7, 0)], (.9, 1.2), None),
    ('hf49fd_012_1h11', 'COIL1 COIL2 COM NO',
     [(1, -8.89, 0), (2, -6.35, 0), (3, 8.89, 0), (4, 3.81, 0)], (2.05, 2.05), 1.45),
    ('hf32f_012_zs3', 'COIL1 COIL2 COM NO NC',
     [(1, 7.62, -3.8), (2, 7.62, 3.8), (3, -5.08, -3.8), (4, -7.62, 3.8), (5, -3.58, 3.8)],
     (2.3, 2.3), 1.7),
    ('jzc_32f_012_hs3_555', 'COIL1 COIL2 COM NO',
     [(1, 7.62, -3.8), (2, 7.62, 3.8), (3, -5.08, -3.8), (4, -7.62, 3.8)], (2.3, 2.3), 1.7),
    ('hyg9605b', '+ -', [(1, 0, -4.1), (2, 0, 4.1)], (2.4, 3.4), None),
    ('tsop4836', 'OUT GND VS', [(1, -2.54, 0), (2, 0, 0), (3, 2.54, 0)], (2, 2), 1.4),
    ('hfd23_012_1zs', 'NC NO COIL1 COIL2 COM',
     [(1, 5.08, -2.54), (2, 5.08, 2.54), (3, 2.54, -2.54), (4, 2.54, 2.54),
      (5, -5.08, -2.54), (5, -5.08, 2.54)], (1.95, 1.95), 1.3),
])
def test_top_view_and_repeated_contacts(suffix, labels, coords, size, drill):
    key, = [k for k in reviewed_masters() if k.endswith('_' + suffix)]
    out = review.ROOT / 'parts' / key / 'data/kicad'
    assets = {a['kind']: sx.parse((out / a['file']).read_text('utf8'))
              for a in json.loads((out / 'manifest.json').read_bytes())['assets']}
    sym, = sx.children(assets.pop('symbol'), 'symbol')
    assert sorted((int(sx.value(p, 'number')), sx.value(p, 'name'))
                  for u in sx.children(sym, 'symbol') for p in sx.children(u, 'pin')) == list(
                      enumerate(labels.split() if isinstance(labels, str) else labels, 1))
    assert set(assets) == ({'machine_solder', 'hand_solder'} if drill else {'machine_solder'})
    for fp in assets.values():
        pads = sx.children(fp, 'pad')
        assert sorted((int(p[1]), *map(float, sx.child(p, 'at')[1:3])) for p in pads) == coords
        for pad in pads:
            assert tuple(map(float, sx.child(pad, 'size')[1:3])) == size
            assert sx.child(pad, 'drill') == (['drill', str(drill)] if drill else None)


def test_mlt8530_isolated_anchors_and_polarity():
    key, = [k for k in reviewed_masters() if k.endswith('_mlt_8530')]
    out = review.ROOT / 'parts' / key / 'data/kicad'
    assets = {a['kind']: sx.parse((out / a['file']).read_text('utf8'))
              for a in json.loads((out / 'manifest.json').read_bytes())['assets']}
    sym, = sx.children(assets['symbol'], 'symbol')
    assert sorted((sx.value(p, 'number'), sx.value(p, 'name'))
                  for u in sx.children(sym, 'symbol') for p in sx.children(u, 'pin')) == [('1', '+'), ('2', '-')]
    pads = sx.children(assets['machine_solder'], 'pad')
    assert sorted((p[1], *map(float, sx.child(p, 'at')[1:3])) for p in pads) == [
        ('', 3.55, -3.55), ('', 3.55, 3.55), ('1', -3.55, -3.55), ('2', -3.55, 3.55)]
    for p in pads:
        assert list(map(float, sx.child(p, 'size')[1:])) == [2.3, 2.3]
        assert set(sx.child(p, 'layers')[1:]) == {'F.Cu', 'F.Mask', 'F.Paste'}


def test_opsco_reverse_mount_preserves_routed_cutout():
    from collections import Counter
    from math import hypot
    key, = [k for k in reviewed_masters() if k.endswith('_sk6812mini_e')]
    path, = (review.ROOT / 'parts' / key / 'data/kicad').rglob('*.kicad_mod')
    fp = sx.parse(path.read_text('utf8'))
    edges = [p for kind in ('fp_line', 'fp_arc') for p in sx.children(fp, kind)
             if sx.value(p, 'layer') == 'Edge.Cuts']
    def point(p, field):
        return tuple(map(float, sx.child(p, field)[1:3]))
    endpoints = Counter(point(p, field) for p in edges for field in ('start', 'end'))
    assert len(endpoints) == 20 and set(endpoints.values()) == {2}
    assert {(-1.7, 0), (1.7, 0), (0, -1.5), (0, 1.5)} <= endpoints.keys()
    corners = {point(p, 'mid') for p in edges if p[0] == 'fp_arc'
               and all(abs(v) > 1.4 for v in point(p, 'mid'))}
    assert len(corners) == 4
    for x, y in corners:
        # Centred 3.30 x 2.90 mm maximum body. Recheck the assembly budget if the relief changes.
        assert hypot(abs(x) - 1.65, abs(y) - 1.45) == pytest.approx(.02929, abs=.0001)


@pytest.mark.parametrize('suffix', ['1010rgbc', 'sk6812mini_e', 'mlt_8530', 'gt_tc026x_hxxx_lx'])
def test_drawing_bound_metadata(suffix):
    key, = [k for k in reviewed_masters() if k.endswith('_' + suffix)]
    part = review.load_yaml(review.ROOT / 'parts_source' / key / 'working.yaml')
    for changed in (dict(dimensions_mm={}), dict(pins={})):
        with pytest.raises(ValueError, match='numbered terminals'):
            verify_ordered_masters(key, dict(part, **changed), part['kicad'])


@pytest.mark.parametrize('suffix', ['el817_b_f', 'srv054pt7', 'sn74alvc16244adggrg4', 'ch340e', 'gt_tc026x_hxxx_lx',
                                    '1010rgbc', 'sk6812mini_e', 'mlt_8530', 'ir2136strpbf', 'friendly_fuse_clip_socket'])
def test_review_rejects_changed_order(suffix):
    key, = [k for k in reviewed_masters() if k.endswith('_' + suffix)]
    part = review.load_yaml(review.ROOT / 'parts_source' / key / 'working.yaml')
    verify_ordered_masters(key, part, part['kicad'])
    for field in ('manufacturer', 'part_number_manufacturer', 'part_number_jlcpcb', 'part_number_lcsc'):
        with pytest.raises(ValueError):
            verify_ordered_masters(key, dict(part, **{field: 'other'}), part['kicad'])


def test_release_requires_prior_hold_new_evidence_and_retained_masters(monkeypatch):
    key, = [k for k in reviewed_masters() if k.endswith('_ina228')]
    part = review.ROOT / 'parts' / key
    history = cad_batches.marker(cad_batches.assignments()[key]['batch']) + 'unresolved'
    row = dict(id=key, status='blocked', result_evidence=history, **dict.fromkeys(review.KINDS, ''))
    monkeypatch.setattr(cad_retry, 'check_previews', lambda path: None)
    for changed, status, note in [
            (dict(id='other'), 'complete', 'new'), (dict(status='complete'), 'complete', 'new'),
            (dict(result_evidence='older'), 'complete', 'new'), ({}, 'complete', 'unresolved'),
            ({}, 'blocked', 'new'), (dict(symbol='different'), 'complete', 'new')]:
        with pytest.raises(ValueError):
            cad_retry.capture(dict(row, **changed), part, status, note, release_held=True)
    result = cad_retry.capture(row, part, 'complete', 'new', release_held=True)
    assert result['result_evidence'] == 'new Previous review: ' + history


# Independent manufacturer pin order. Special numbering stays visible here,
# including WCH paddle 0 and the four non-contiguous Toshiba leads.
ELECTRICAL = {
    'my1690x_16s': (range(1, 17), 'DACR BUSY GND DC5V 3V3_LDO SD_CLK SD_CMD SD_DAT VCOM DM DP RX TX AGND VPN DACL',
                    'oovvwobbpbbiovpo'),
    'through_hole_cr1220': ([1, 2], 'CELL+ CELL-', 'pp'),
    'cj431_ta': (range(1, 4), 'REF A K', 'ipp'),
    'blx_atype_fuse_holder_xc_7': ([1, 2], 'END1 END2', 'pp'),
    'bmv080': (range(1, 14), 'VDDL VSSA VDDA CSB/IAB1 MOSI/SDA SCK/SCL PS VDDIO VSSD VDDD MISO/IAB0 ~{IRQ} DNC',
               'vvvibiivvvbon'),
    'esp8285h16': (range(1, 34),
                   'VDDA LNA VDD3P3 VDD3P3 VDD_RTC TOUT CHIP_EN XPD_DCDC MTMS MTDI VDDPST MTCK MTDO GPIO2 GPIO0 '
                   'GPIO4 VDDPST SDIO_DATA_2 SDIO_DATA_3 SDIO_CMD SDIO_CLK SDIO_DATA_0 SDIO_DATA_1 GPIO5 U0RXD '
                   'U0TXD XTAL_OUT XTAL_IN VDDD VDDA RES12K ~{EXT_RSTB} GND',
                   'vbvvniibbb' 'vbbbbbvbbb' 'bbbbbbbbvv' 'iiv'),
    'tlp701_tp_f': (range(1, 7), 'A NC K GND VO VCC', 'pnpvov'),
    'ap7361c_3_3v': (range(1, 10), 'OUT NC NC GND EN NC NC IN EP_GND', 'wnnvinnvv'),
    'ch342f': (range(25),
               'EP_GND ~{RI0} GND UD+ UD- VIO V3 VDD5 VBUS ~{RST} ~{CTS1} ~{RTS1} RXD1 TXD1 '
               '~{DSR1}/TNOW1 ~{DTR1}/TNOW1 ~{DCD1} ~{RI1} ~{CTS0} ~{RTS0} RXD0 TXD0 ~{DSR0} ~{DTR0}/TNOW0 ~{DCD0}',
               'pivbbvpvii' 'ioioboiiio' 'ioioi'),
    'ch343p': (range(17),
               'EP_GND VIO GND VDD5 TXD RXD V3 UD+ UD- VBUS ~{ACT} ~{DCD} ~{DTR}/TNOW ~{RTS} ~{DSR} ~{CTS} ~{RI}',
               'pvvvoipbbi' 'oiooiii'),
    'slb9665': (range(1, 34),
                'VDD NC NC GPIO_OD PP NC NC NC_RESET_OPT VDD VDD NC NC NC NC NC GND NC ~{LRESET} LAD3 VDD '
                'LAD2 LCLK ~{LFRAME} LAD1 VDD GND LAD0 SERIRQ NC NC NC GND EP_GND',
                'vnnbinnpvv' 'nnnnnvnibv' 'biibvvbbnn' 'nvv'),
    'slb9670': (range(1, 34),
                'NCI/VDD GND NCI NCI NCI GPIO PP VDD GND NCI NCI NCI NCI NCI/VDD NCI NCI/GND '
                '~{RST} ~{PIRQ} SCLK ~{CS} MOSI VDD GND MISO NCI NCI NCI NCI NC NC NCI GND EP_GND',
                'pvpppbivvp' 'pppvppicii' 'ivvtppppnn' 'pvv'),
    'dg419dy_t1_e3': (range(1, 9), 'D S1 GND V+ VL IN V- S2', 'ppvvvivp'),
    'fds4935bz': (range(1, 9), 'S2 G2 S1 G1 D1 D1 D2 D2', 'pipipppp'),
    'tlp185_gb_tplse': ([1, 3, 4, 6], 'A K E C', 'pppc'),
    'neo_f10n': (range(1, 25),
                 'SAFEBOOT_N Reserved TIMEPULSE EXTINT Reserved Reserved Reserved RESET_N VCC_RF GND RF_IN '
                 'GND GND LNA_EN Reserved Reserved Reserved Reserved Reserved TXD RXD V_BCKP VCC GND',
                 'inoinnniwv' 'ivvonnnnno' 'ivvv'),
}


def _check_electrical(key, pins):
    (numbers, names, types), = [v for k, v in ELECTRICAL.items() if key.endswith('_' + k)]
    kinds = dict(i='input', p='passive', b='bidirectional', o='output', v='power_in', c='open_collector',
                 n='no_connect', w='power_out', t='tri_state')
    ordered = sorted(pins, key=lambda p: int(sx.value(p, 'number')))
    assert [(int(sx.value(p, 'number')), sx.value(p, 'name'), p[1]) for p in ordered] == list(
        zip(numbers, names.split(), map(kinds.get, types), strict=True))


@pytest.mark.parametrize('key', sorted(PASSIVE_CONTACTS.keys() | SCHEMATIC_ONLY.keys()))
def test_symbol_only_release(key):
    row = decisions()[key]
    part = review.load_yaml(review.ROOT / 'parts_source' / key / 'working.yaml')
    assert part['kicad_assembly_note'] == row['reason']
    assert part['kicad']['allow_project_fallback'] is False
    assert not part['kicad']['machine_solder'] and not part['kicad']['hand_solder']
    out = review.ROOT / 'parts' / key / 'data/kicad'
    manifest = json.loads((out / 'manifest.json').read_bytes())
    assert manifest['status'] == 'partial_approved'
    assert partial_matches(row, manifest['assets'])
    asset, = manifest['assets']
    assert asset['kind'] == 'symbol' and asset['source'] == row['symbol']
    sym, = sx.children(sx.parse((out / asset['file']).read_text('utf8')), 'symbol')
    assert not sx.property_value(sym, 'Footprint')
    pins = [p for u in sx.children(sym, 'symbol') for p in sx.children(u, 'pin')]
    if key in SYMBOL_RECIPES:
        from kicad_agents import cad_custom
        spec = cad_custom.recipe(key)
        assert 'footprint' not in spec
        assert sx.property_value(sym, 'Value') == SYMBOL_RECIPES[key][3]
        with pytest.raises(ValueError, match='Unregistered'):
            cad_custom.check(key, dict(part['kicad'], machine_solder=row['symbol']), None)
        if key.endswith('_16_by_2_backlight_yellow'):
            assert 'Parallel 16x2 reference only' in row['reason']
            assert not part.get('pins') and not part.get('dimensions_mm')
            roles = dict(VSS=('VSS', 'power_in'), VDD=('VDD', 'power_in'), VO=('VO', 'input'),
                         RS=('RS', 'input'), RW=('R/W', 'input'), E=('E', 'input'),
                         A=('LEDA', 'passive'), K=('LEDK', 'passive'))
            roles.update({f'D{i}': (f'DB{i}', 'bidirectional') for i in range(8)})
            assert len(pins) == 16
            assert {sx.value(p, 'number'): (sx.value(p, 'name'), p[1]) for p in pins} == roles
        elif key.endswith('_ndr_420_315_8p'):
            assert 'frequency' in row['reason'] and 'Empty positions omitted' in row['reason']
            assert len(pins) == 4 and all(p[1] == 'passive' for p in pins)
            assert {sx.value(p, 'number'): sx.value(p, 'name') for p in pins} == dict(
                X1='IO1', X2='IO2', G1='CASE1', G2='CASE2')
            assert part['dimensions_mm'] == {'length': 5, 'width': 5}
        elif key.startswith('electronic_switch_navigation_'):
            roles = dict(U='Up', R='Right', D='Down', L='Left', C='Center')
            roles.update({'COM': 'Common'} if '7_5_mm' in key else {f'G{i}': f'Return{i}' for i in range(1, 6)})
            assert {sx.value(p, 'number'): sx.value(p, 'name') for p in pins} == roles
            assert len(pins) == len(roles) and all(p[1] == 'passive' for p in pins)
            assert not part.get('pins') and not part.get('package_drawing')
        elif key.endswith(('_si7201_b_06_iv', '_si7211_b_00_iv', '_ltr_507als_01')):
            assert not part.get('dimensions_mm') and not part.get('package_drawing')
            aliases = {'AGND': 'AG', 'LEDGND': 'LG', 'VLEDC': 'VL'}
            assert all(sx.value(p, 'number') == aliases.get(sx.value(p, 'name'), sx.value(p, 'name')) for p in pins)
            if key.endswith('_ltr_507als_01'):
                roles = dict(VDD='power_in', AGND='power_in', LEDGND='power_in', VLEDC='passive',
                             SDA='bidirectional', SCL='input', SEL='input', INT='passive')
            else:
                roles = dict(VDD='power_in', GND='power_in',
                             OUT='output' if 'si7211' in key else 'passive')
            assert len(pins) == len(roles)
            assert {sx.value(p, 'name'): p[1] for p in pins} == roles
        elif key.endswith('_esp_12s'):
            assert part['ic_function'] == 'wifi'
            assert 'Bluetooth' not in part['name_short']
            assert not part.get('dimensions_mm') and not part.get('package_drawing')
            ordered = sorted(pins, key=lambda p: int(sx.value(p, 'number')))
            assert [sx.value(p, 'number') for p in ordered] == [str(i) for i in range(1, 17)]
            assert [sx.value(p, 'name') for p in ordered] == (
                'RST ADC EN GPIO16 GPIO14 GPIO12 GPIO13 VCC GND GPIO15 GPIO2 GPIO0 GPIO4 GPIO5 RXD0/GPIO3 TXD0/GPIO1'.split())
            assert [p[1] for p in ordered] == ['input'] * 3 + ['bidirectional'] * 4 + ['power_in'] * 2 + ['bidirectional'] * 7
        elif key.endswith('_qt200h1201'):
            ordered = sorted(pins, key=lambda p: int(sx.value(p, 'number')))
            assert [sx.value(p, 'number') for p in ordered] == [str(i) for i in range(1, 13)]
            assert [sx.value(p, 'name') for p in ordered] == 'GND BL2? BL3? VDD GND GND D/C CS SCL SDA RESET GND'.split()
            assert [p[1] for p in ordered] == (['power_in', 'passive', 'passive'] + ['power_in'] * 3
                                              + ['input'] * 3 + ['bidirectional', 'input', 'power_in'])
            assert 'polarity unverified' in row['reason']
        elif key.endswith('_1205_rgb'):
            assert len(pins) == 4 and all(p[1] == 'passive' for p in pins)
            assert {sx.value(p, 'number'): sx.value(p, 'name') for p in pins} == {
                'R': 'R', 'G': 'G', 'B': 'B', 'COM': 'COM?'}
            assert 'Common polarity unknown' in row['reason']
        elif key.endswith('_sot_363_6_mosfet_n_channel_dual'):
            assert len(pins) == 6
            assert {sx.value(p, 'number'): (sx.value(p, 'name'), p[1]) for p in pins} == {
                s: (s, 'input' if s.startswith('G') else 'passive') for s in 'G1 D1 S1 G2 D2 S2'.split()}
            assert 'independent' in row['reason']
        elif key == 'electronic_sensor_mq_6_pin':
            assert len(pins) == 6 and all(p[1] == 'passive' for p in pins)
            assert {sx.value(p, 'number'): sx.value(p, 'name') for p in pins} == {
                'H1': 'Heater', 'H2': 'Heater', 'A1': 'A', 'A2': 'A', 'B1': 'B', 'B2': 'B'}
            assert 'No MQ model selected' in row['reason']
        elif key == 'electronic_sensor_pir_3_pin_am312':
            assert len(pins) == 3
            assert {sx.value(p, 'number'): (sx.value(p, 'name'), p[1]) for p in pins} == {
                'V+': ('VCC', 'power_in'), 'OUT': ('OUT', 'output'), 'GND': ('GND', 'power_in')}
            assert 'logical connections' in row['reason']
        elif part.get('part_number_lcsc') in ('C5116', 'C5117'):
            assert len(pins) == 4 and all(p[1] == 'passive' for p in pins)
            assert {sx.value(p, 'number'): sx.value(p, 'name') for p in pins} == {
                'A': 'Anode', 'K': 'Cathode', 'C': 'Collector', 'E': 'Emitter'}
            assert 'logical functions only' in row['reason']
        elif part.get('part_number_lcsc') == 'C2341':
            assert len(pins) == 12
            assert {sx.value(p, 'number'): sx.value(p, 'name') for p in pins} == {
                **{bank + str(i): name for bank in 'AB'
                   for i, name in enumerate(('VBUS', 'D-', 'D+', 'GND'), 1)},
                **{f'SH{i}': 'SHELL' for i in range(1, 5)}}
            assert all(p[1] == 'passive' for p in pins)
        elif '_connector_micro_sd_' in key:
            expected = 'DAT2 DAT3/CD CMD VDD CLK VSS DAT0 DAT1 DETECT CD_COMMON'.split()
            assert len(pins) == 11
            assert {sx.value(p, 'number'): sx.value(p, 'name') for p in pins} == {
                **{str(i): name for i, name in enumerate(expected, 1)}, 'SH': 'SHIELD'}
            assert all(p[1] == 'passive' for p in pins if sx.value(p, 'number') in ('9', '10', 'SH'))
        elif key.endswith('_ap4953gm'):
            assert len(pins) == 8
            assert {sx.value(p, 'number'): (sx.value(p, 'name'), p[1]) for p in pins} == {
                'G1': ('G1', 'input'), 'S1': ('S1', 'passive'), 'D1A': ('D1', 'passive'), 'D1B': ('D1', 'passive'),
                'G2': ('G2', 'input'), 'S2': ('S2', 'passive'), 'D2A': ('D2', 'passive'), 'D2B': ('D2', 'passive')}
        elif key.endswith('_ant3216ll00r2400a'):
            assert sorted((sx.value(p, 'number'), sx.value(p, 'name'), p[1]) for p in pins) == [
                ('S1', 'FEED', 'passive'), ('S2', 'SOLDER', 'passive')]
        elif part.get('part_number_lcsc') != 'C3409':
            _check_electrical(key, pins)
    if part.get('part_number_lcsc') == 'C3409' or key in PASSIVE_CONTACTS or row['symbol'].startswith('Connector_Generic:'):
        if part.get('part_number_lcsc') == 'C3409':
            banks, count = 2, 50
        else:
            grid = row['symbol'].split('Conn_')[1].split('_')[0]
            banks, count = map(int, grid.split('x'))
        assert f'_{banks * count}_pin' in key
        assert len(pins) == banks * count
        for i, p in enumerate(sorted(pins, key=lambda pin: int(sx.value(pin, 'number')))):
            assert p[1] == 'passive' and sx.value(p, 'number') == str(i + 1)
            assert sx.value(p, 'name') == f'Pin_{i + 1}'
            x, y = map(float, sx.child(p, 'at')[1:3])
            if i == 0:
                top = y
            assert (x < 0) == (i % banks == 0)
            assert top - y == pytest.approx(2.54 * (i // banks))
    elif row['symbol'] in ('Transistor_BJT:Q_PNP_BCE', 'Transistor_FET:Q_NMOS_GDS', 'Device:Filter_EMI_LL'):
        by_role = {sx.value(p, 'number'): p for p in pins}
        assert all(sx.value(p, 'name') == role for role, p in by_role.items())
        assert 'logical' in sx.property_value(sym, 'Description')
        if row['symbol'] == 'Device:Filter_EMI_LL':
            assert len(pins) == 4 and all(p[1] == 'passive' for p in pins)
            for path in ('A', 'B'):
                left, right = [sx.child(by_role[path + n], 'at') for n in ('1', '2')]
                assert float(left[1]) < 0 < float(right[1]) and left[2] == right[2]
        else:
            roles = 'BCE' if key.endswith('_pnp') else 'GDS'
            assert len(pins) == 3
            assert [by_role[r][1] for r in roles] == ['input', 'passive', 'passive']
    elif key.endswith(('_ml414h', '_nx3225gd', '_1206_bottom_green')):
        roles, value = {'Device:Battery_Cell': (['+', '-'], 'Rechargeable cell'),
                        'Device:Crystal': (['X1', 'X2'], 'Crystal (verify order)'),
                        'Device:LED': (['K', 'A'], 'Green LED')}[row['symbol']]
        assert sx.property_value(sym, 'Value') == value
        assert 'logical' in sx.property_value(sym, 'Description')
        assert [(sx.value(p, 'number'), sx.value(p, 'name'), p[1]) for p in pins] == [
            (role, role, 'passive') for role in roles]
    elif row['symbol'] in ('Device:RotaryEncoder_Switch', 'Connector_Audio:AudioJack4'):
        roles = {'A', 'B', 'C', 'S1', 'S2'} if 'encoder' in key else {'R1', 'R2', 'S', 'T'}
        assert {sx.value(p, 'number') for p in pins} == roles
        assert len(pins) == len(roles) and all(p[1] == 'passive' for p in pins)
        assert not part.get('pins') and not part.get('package_drawing')
    elif row['symbol'].startswith('Device:'):
        if key.endswith('_tantalum_4_7_micro_farad_16_volt'):
            assert row['symbol'] == 'Device:C_Polarized'
            assert part['lcsc_research_status'] == 'rejected' and 'C6387914' in part['procurement_notes']
            assert not any(part.get(f) for f in ('part_number_lcsc', 'part_numbers_lcsc', 'product_url',
                                                 'manufacturer', 'part_number_manufacturer'))
        ordered = sorted(pins, key=lambda p: int(sx.value(p, 'number')))
        assert all(p[1] == 'passive' for p in ordered)
        if 'bridge_rectifier' in key:
            assert [sx.value(p, 'name') for p in ordered] == ['+', '', '', '-']
        else:
            assert [sx.value(p, 'number') for p in ordered] == ['1', '2']
            if row['symbol'] == 'Device:Buzzer':
                assert [sx.value(p, 'name') for p in ordered] == ['+', '-']
                assert 'Verify physical polarity' in row['reason']
            if row['symbol'] == 'Device:Crystal':
                assert '3.579545 MHz' in part['name_short']
                assert part['lcsc_search'] == '3225 3.579545MHz'
                assert 'logical resonator electrodes' in row['reason']
    elif row['symbol'] == 'Connector:Barrel_Jack_Switch':
        assert '2 centre and 1 sleeve' in row['reason'] and 'plug-in/out' in row['reason']
        assert len(pins) == 3 and all(p[1] == 'passive' for p in pins)
        # KiCad places centre above switch above sleeve. Avoid stock pad numbers.
        order = sorted(pins, key=lambda p: float(sx.child(p, 'at')[2]), reverse=True)
        assert [(sx.value(p, 'number'), sx.value(p, 'name')) for p in order] == [
            ('P', 'P'), ('SW', 'SW'), ('S', 'S')]
    elif row['symbol'] == 'Switch:SW_DIP_x03':
        assert 'three independent SPST' in part['name_short']
        assert '1-6, 2-5, 3-4' in row['reason'] and '1-2, 3-4, 5-6' in row['reason']
        assert len(pins) == 6 and all(p[1] == 'passive' for p in pins)
        coords = {int(sx.value(p, 'number')): tuple(map(float, sx.child(p, 'at')[1:3])) for p in pins}
        for i in range(1, 4):
            assert coords[i][0] < 0 < coords[7-i][0] and coords[i][1] == coords[7-i][1]
    elif row['symbol'] == 'Relay:Relay_SPST-NO':
        assert {sx.value(p, 'number') for p in pins} == {'A1', 'A2', '13', '14'}
        assert len(pins) == 4 and all(p[1] == 'passive' for p in pins)
        assert 'nonpolar' in row['reason'] and 'logical labels only' in row['reason']
    elif key not in SYMBOL_RECIPES:
        actual = {sx.value(p, 'number'): sx.value(p, 'name') for p in pins}
        if row['symbol'] in ('Switch:SW_Push', 'Connector:Conn_Coaxial'):
            assert len(pins) == 2 and all(p[1] == 'passive' for p in pins)
            assert actual == ({'1': 'In', '2': 'Ext'} if row['symbol'] == 'Connector:Conn_Coaxial'
                              else {'1': '1', '2': '2'})
        elif row['symbol'] == 'Connector:USB_B_Micro':
            assert actual == {'1': 'VBUS', '2': 'D-', '3': 'D+', '4': 'ID', '5': 'GND', 'SH': 'Shield'}
        elif '_usb_c_' in key:
            assert actual == {**{bank + str(n): name for bank in 'AB' for n, name in
                                 [(1, 'GND'), (4, 'VBUS'), (6, 'D+'), (7, 'D-'), (9, 'VBUS'), (12, 'GND')]},
                              'A5': 'CC1', 'B5': 'CC2', 'A8': 'SBU1', 'B8': 'SBU2', 'SH': 'SHIELD'}
        else:
            assert actual == {'1': 'VBUS', '2': 'D-', '3': 'D+', '4': 'GND', 'SH': 'Shield'}
    for field in ('part_number_manufacturer', 'part_number_lcsc', 'manufacturer', 'part_number_jlcpcb'):
        changed = dict(part, kicad=part['kicad'].copy(), **{field: 'other'})
        apply_decision(changed)
        assert changed['kicad_review_blocked'] and not changed['kicad']['symbol']
        assert 'kicad_assembly_note' not in changed


@pytest.mark.parametrize('name, digest', [
    ('CH342F', '76cb44fef3f4ad6adb68b6fa2ebdd143ae760739c19f7a91dbbd3907eab27adb'),
    ('CH343P', '6d333dc2126b7b729aae705eccbf543f953c4be97e55ae328b820c59c8827b81'),
    ('SLB9665', '337ecd79c4da25ef00e84be9c5fcf648c638fd3ef7bac895c1c31e03eefda6c7'),
    ('SLB9670', 'cfc1f2bc55351f96aae46bfd15fa64d7c850f82c310410dd8b40000f70c4a3a9'),
    ('AP7361C-33', 'fa8ec885f956c5f3b14c3cf29c617b9ba5710f40d05a7cb9d4e8a9a34bc0ff14'),
    ('FDS4935BZ', '927c5b8b100374a5091eeff56e042529e7b19967a73fd35f9065778a323df64f'),
])
def test_footprint_promotion(name, digest, monkeypatch):
    from working_oomp_populate_kicad_reviewed import PROMOTED_SYMBOL_HASHES
    suffix = 'ap7361c_3_3v' if name == 'AP7361C-33' else name.lower()
    key, = [k for k in PROMOTED_SYMBOL_HASHES if k.endswith('_' + suffix)]
    part = review.load_yaml(review.ROOT / 'parts_source' / key / 'working.yaml')
    verify_ordered_masters(key, part, part['kicad'])
    for field in ('part_number_manufacturer', 'part_number_lcsc', 'part_number_jlcpcb'):
        with pytest.raises(ValueError):
            verify_ordered_masters(key, dict(part, **{field: 'other'}), part['kicad'])
    root = review.ROOT / 'parts' / key
    out = root / 'data/kicad'
    manifest = json.loads((out / 'manifest.json').read_bytes())
    assets = {a['kind']: a for a in manifest['assets']}
    assert set(assets) == {'symbol', 'machine_solder'}
    assert assets['symbol']['source_sha256'] == PROMOTED_SYMBOL_HASHES[key] == digest
    sym, = sx.children(sx.parse((out / assets['symbol']['file']).read_text('utf8')), 'symbol')
    assert sx.property_value(sym, 'Value') == name
    assert sx.property_value(sym, 'Footprint') == 'OOMP_MachineSolder:' + key
    pins = [p for u in sx.children(sym, 'symbol') for p in sx.children(u, 'pin')]
    _check_electrical(key, pins)
    if name in ('AP7361C-33', 'FDS4935BZ'):
        _check_two_row_lands(name, out, assets, part)
    else:
        _check_qfn(name, out, assets)
    history = 'Symbol only Previous review: ' + cad_batches.marker(cad_batches.assignments()[key]['batch'])
    row = dict(id=key, status='partial_approved', result_evidence=history, symbol='OOMP_Custom:' + key,
               machine_solder='', hand_solder='', generated_symbol_pins=' '.join(
                   sx.value(p, 'number') + '=' + sx.value(p, 'name') for p in pins))
    monkeypatch.setattr(cad_retry, 'check_previews', lambda path: None)
    for change in [dict(status='blocked'), dict(symbol='different'), dict(generated_symbol_pins='changed'),
                   dict(machine_solder='other'), dict(result_evidence='missing')]:
        with pytest.raises(ValueError):
            cad_retry.capture(dict(row, **change), root, 'complete', 'new', complete_symbol=True)
    assert cad_retry.capture(row, root, 'complete', 'new', complete_symbol=True)['machine_solder'] == row['symbol']


@pytest.mark.parametrize('suffix, function, length, width', [
    ('sn65lvds32dr', 'quad_lvds_line_receiver', 9.9, 3.9),
    ('sn74lvcr162245dggr', '16_bit_asynchronous_bus_transceiver', 12.5, 6.1),
])
def test_ti_legacy_id_and_actual_function(suffix, function, length, width):
    key, = [k for k in reviewed_masters() if k.endswith('_' + suffix)]
    part = review.load_yaml(review.ROOT / 'parts_source' / key / 'working.yaml')
    assert part['ic_function'] == function
    assert part['dimensions_mm']['length'] == length
    assert part['dimensions_mm']['width'] == width
    assert ('receiver' if length == 9.9 else 'asynchronous') in part['name_readable']
    for field in ('manufacturer', 'part_number_jlcpcb', 'ic_function'):
        with pytest.raises(ValueError):
            verify_ordered_masters(key, dict(part, **{field: 'other'}), part['kicad'])


def _check_two_row_lands(name, out, assets, part):
    from kicad_agents import cad_measure

    mos = name == 'FDS4935BZ'
    fp = sx.parse((out / assets['machine_solder']['file']).read_text('utf8'))
    metrics = cad_measure.measure(fp, None if mos else '9')
    assert len(metrics['pads']) == (8 if mos else 13)
    pads = {p['number']: p for p in metrics['pads'] if p['number']}
    x, step, size = (2.80, 1.27, [1.75, .65]) if mos else (1.375, .65, [.65, .30])
    for n in range(1, 9):
        pad = pads[str(n)]
        assert pad['xy'] == pytest.approx([(-x if n < 5 else x), (min(n, 9-n)-2.5)*step])
        assert pad['size'] == size and 'F.Paste' in pad['layers']
        assert pad['overrides'].get('solder_mask_margin') == (None if mos else .05)
    if mos:
        assert part['dimensions_mm'] == {'length': 4.9, 'width': 3.9}
        assert part['package_drawing']['overall'] == [6.0, 4.9]
        assert '751EB' in sx.value(fp, 'descr')
        return
    assert pads['9']['xy'] == [0, 0] and pads['9']['size'] == [1.5, 2.25]
    assert 'F.Paste' not in pads['9']['layers']
    assert 'C1=2.35' in part['kicad_assembly_note']
    stencil = metrics['stencil']
    assert stencil['aperture_count'] == 4 and not stencil['drills_to_review']
    assert stencil['min_axis_web_lower_bound_mm'] == .15
    assert stencil['nominal_percent_of_reference_land'] == pytest.approx(62.422)


def _check_qfn(name, out, assets):
    from kicad_agents import cad_measure

    # Legs per side, centre, length, width, EP, web and rounded stencil coverage.
    per_side, x, length, width, size, web, coverage = {
        'ESP8285H16': (8, 2.45, .8, .25, 3.7, .36, 63.3002),
        'CH342F': (6, 1.9875, .775, .25, 2.8, .27, 62.4107),
        'CH343P': (4, 1.4875, .775, .30, 1.8, .17, 62.2605),
        'SLB9665': (8, 2.4, .7, .25, 3.6, .23, 61.8347),
        'SLB9670': (8, 2.4, .7, .25, 3.6, .23, 61.8347),
    }[name]
    ep = '0' if name.startswith('CH') else '33'
    metrics = cad_measure.measure(sx.parse((out / assets['machine_solder']['file']).read_text('utf8')), ep)
    paddle, = [p for p in metrics['pads'] if p['number'] == ep]
    assert paddle['xy'] == [0, 0] and paddle['size'] == [size, size]
    pads = sorted((p for p in metrics['pads'] if p['number'] not in ('', ep)), key=lambda p: int(p['number']))
    assert [int(p['number']) for p in pads] == list(range(1, 4 * per_side + 1))
    for i, pad in enumerate(pads):
        side, index = divmod(i, per_side)
        t = (index - (per_side - 1) / 2) * .5
        assert pad['xy'] == [[-x, t], [t, x], [x, -t], [-t, -x]][side]
        assert pad['size'] == ([width, length] if side % 2 else [length, width])
        assert pad['overrides'].get('solder_mask_margin') == (.05 if name.startswith('SLB') else None)
    stencil = metrics['stencil']
    assert stencil['aperture_count'] == (9 if name.startswith('SLB') else 4) and not stencil['drills_to_review']
    assert stencil['min_axis_web_lower_bound_mm'] == web
    assert stencil['nominal_percent_of_reference_land'] == pytest.approx(coverage)


def test_esp8285h16_radio_and_pinout():
    from working_oomp_populate_kicad_reviewed import ESP8285_H16 as key
    part = review.load_yaml(review.ROOT / 'parts_source' / key / 'working.yaml')
    assert part['ic_function'] == 'wifi' and 'Wi-Fi' in part['name_readable']
    verify_ordered_masters(key, part, part['kicad'])
    for field in ('manufacturer', 'part_number_manufacturer', 'part_number_lcsc', 'part_number_jlcpcb', 'ic_function'):
        with pytest.raises(ValueError):
            verify_ordered_masters(key, dict(part, **{field: 'other'}), part['kicad'])
    out = review.ROOT / 'parts' / key / 'data/kicad'
    assets = {a['kind']: a for a in json.loads((out / 'manifest.json').read_bytes())['assets']}
    assert set(assets) == {'symbol', 'machine_solder'}
    sym, = sx.children(sx.parse((out / assets['symbol']['file']).read_text('utf8')), 'symbol')
    assert sx.property_value(sym, 'Footprint') == 'OOMP_MachineSolder:' + key
    _check_electrical(key, [p for u in sx.children(sym, 'symbol') for p in sx.children(u, 'pin')])
    _check_qfn('ESP8285H16', out, assets)
