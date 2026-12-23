import copy

import pytest

from kicad_agents import kicad_library_agent as cad


def test_manufacturer_lands_and_maximum_envelope():
    path = cad.Masters().footprint_path('Package_SO:SOIC-8_3.9x4.9mm_P1.27mm')
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    footprint = cad.infineon_ms012aa_recommended_lands(master)
    pads = {str(p[1]): p for p in cad.sx.children(footprint, 'pad')}
    assert set(pads) == {str(n) for n in range(1, 9)}
    for n, pad in pads.items():
        n = int(n)
        expected = (-2.34, -1.905 + (n - 1) * 1.27) if n <= 4 else (2.34, 1.905 - (n - 5) * 1.27)
        assert tuple(map(float, cad.sx.child(pad, 'at')[1:3])) == pytest.approx(expected)
        assert tuple(map(float, cad.sx.child(pad, 'size')[1:3])) == pytest.approx((1.78, .72))
        assert pad[2] == 'smd'
    rect, = [x for x in cad.sx.children(footprint, 'fp_rect') if cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert tuple(map(float, cad.sx.child(rect, 'start')[1:3])) == (-3.7, -3.0)
    assert tuple(map(float, cad.sx.child(rect, 'end')[1:3])) == (3.7, 3.0)
    # Max protruding body envelope +/-2.25 x +/-2.65 and outer lands +/-3.23 x +/-2.265.
    assert 3.7 - 3.23 >= .25 and 3.0 - 2.65 >= .25
    changed = copy.deepcopy(master)
    cad.sx.child(cad.sx.children(changed, 'pad')[0], 'size')[1] = cad.sx.Atom('2')
    with pytest.raises(ValueError, match='pad geometry'):
        cad.infineon_ms012aa_recommended_lands(changed)


@pytest.mark.parametrize('suffix,master,pin_names', [
    ('ir2101strpbf', 'Driver_FET:IR2101', ['VCC', 'HIN', 'LIN', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('ir2103strpbf', 'Driver_FET:IR2103', ['VCC', 'HIN', '~{LIN}', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('ir2104strpbf', 'Driver_FET:IR2104', ['VCC', 'IN', '~{SD}', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('ir2108strpbf', 'Driver_FET:IR2108', ['VCC', 'HIN', '~{LIN}', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('ir2109strpbf', 'Driver_FET:IR2109', ['VCC', 'IN', '~{SD}', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('ir2184strpbf', 'Driver_FET:IR2184', ['IN', '~{SD}', 'COM', 'LO', 'VCC', 'VS', 'HO', 'VB']),
    ('irs2103strpbf', 'Driver_FET:IRS2103', ['VCC', 'HIN', '~{LIN}', 'COM', 'LO', 'VS', 'HO', 'VB']),
    ('ir2111spbf', 'Driver_FET:IR2111', ['VCC', 'IN', 'COM', 'LO', 'NC', 'VS', 'HO', 'VB']),
])
def test_exact_part_is_complete_and_current(suffix, master, pin_names):
    import json
    import yaml
    key = 'electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_' + suffix
    directory = cad.ROOT / 'parts' / key
    part = yaml.safe_load((directory / 'working.yaml').read_text(encoding='utf8'))
    manifest = json.loads((directory / 'data/kicad/manifest.json').read_text(encoding='utf8'))
    assert manifest['status'] == 'complete'
    assert part['kicad_land_pattern'] == 'infineon_ms012aa_recommended_lands'
    assert part['kicad']['allow_project_fallback'] is False
    assert {(a['kind'], a['source']) for a in manifest['assets']} == {
        ('symbol', master),
        ('machine_solder', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm')}
    symbol_asset, = [a for a in manifest['assets'] if a['kind'] == 'symbol']
    library = cad.sx.parse((directory / 'data/kicad' / symbol_asset['file']).read_text(encoding='utf8'))
    symbol = cad.sx.children(library, 'symbol')[0]
    pins = {cad.sx.value(p, 'number'): (cad.sx.value(p, 'name'), p[1]) for u in cad.sx.children(symbol, 'symbol') for p in cad.sx.children(u, 'pin')}
    assert {number: name for number, (name, _) in pins.items()} == {str(n): name for n, name in enumerate(pin_names, 1)}
    if suffix == 'ir2111spbf':
        assert pins['5'] == ('NC', 'no_connect')
    asset, = [a for a in manifest['assets'] if a['kind'] == 'machine_solder']
    footprint = cad.sx.parse((directory / 'data/kicad' / asset['file']).read_text(encoding='utf8'))
    assert len(cad.sx.children(footprint, 'pad')) == 8
    assert all(tuple(map(float, cad.sx.child(p, 'size')[1:3])) == (1.78, .72) for p in cad.sx.children(footprint, 'pad'))
    assert cad.library_current(part, directory)
