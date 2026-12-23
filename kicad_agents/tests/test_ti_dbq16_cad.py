import copy
from pathlib import Path
import pytest
from kicad_agents import kicad_library_agent as cad


def test_ti_cb3q3257_master_channels_and_controls():
    symbol = cad.Masters().symbol('74xx:74CBTLV3257')
    units = cad.sx.children(symbol, 'symbol')
    channels = []
    for unit in units[:4]:
        pins = cad.sx.children(unit, 'pin')
        assert all(p[1] == 'passive' for p in pins)
        channels.append({str(cad.sx.value(p, 'number')): tuple(map(float, cad.sx.child(p, 'at')[1:3])) for p in pins})
    assert channels == [
        {'2': (7.62, 2.54), '3': (7.62, -2.54), '4': (-7.62, 0)},
        {'5': (7.62, 2.54), '6': (7.62, -2.54), '7': (-7.62, 0)},
        {'9': (-7.62, 0), '10': (7.62, -2.54), '11': (7.62, 2.54)},
        {'12': (-7.62, 0), '13': (7.62, -2.54), '14': (7.62, 2.54)},
    ]
    controls = {str(cad.sx.value(p, 'number')): (str(cad.sx.value(p, 'name')), str(p[1]))
                for p in cad.sx.children(units[4], 'pin')}
    assert controls == {'1': ('S', 'input'), '8': ('GND', 'power_in'),
                        '15': ('~{OE}', 'input'), '16': ('VCC', 'power_in')}


def test_dbq16_lands_and_courtyard():
    path = Path(cad.Masters().library_root) / 'footprints/Package_SO.pretty/SSOP-16_3.9x4.9mm_P0.635mm.kicad_mod'
    master = cad.sx.parse(path.read_text(encoding='utf8'))
    result = cad.ti_dbq16_courtyard(master)
    assert cad.sx.children(result, 'pad') == cad.sx.children(master, 'pad')
    courtyard = [x for x in result if isinstance(x, list) and cad.sx.value(x, 'layer') == 'F.CrtYd']
    assert len(courtyard) == 1 and cad.sx.tag(courtyard[0]) == 'fp_rect'
    assert list(map(float, cad.sx.child(courtyard[0], 'start')[1:3])) == [-3.7, -2.91]
    assert 2.91 >= 5.00 / 2 + .1524 + .25
    bad = copy.deepcopy(master)
    cad.sx.child(cad.sx.children(bad, 'pad')[0], 'at')[1] = cad.sx.Atom('-2.5')
    with pytest.raises(ValueError):
        cad.ti_dbq16_courtyard(bad)
