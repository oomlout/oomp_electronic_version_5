import math
from xml.etree import ElementTree

import pytest

from kicad_agents import cad_custom as custom, cad_measure as measure, kicad_sexpr as sx


def draft():
    return custom.recipe('thermal_draft', custom.ROOT/'kicad_agents/examples/cad_thermal_draft.yaml')


def test_bore_and_slot_at_worst_case():
    assert measure.bore([1, 1], [.8], .1)['positive_clearance'] is False
    assert measure.bore([1, 1], [.6, .6], .05)['radial_margin_mm'] == pytest.approx(.45-.3*math.sqrt(2))
    assert not measure.bore([.7, .7], [.6, .6], 0)['positive_clearance']
    assert measure.bore([2, 1], [1.4, .6], .01)['positive_clearance']
    assert not measure.bore([1, 2], [1.4, .6], .01)['positive_clearance']
    assert not measure.bore([1, 2], [.9, 1.9], 0)['positive_clearance']
    with pytest.raises(ValueError):
        measure.bore([1, 1], [.6], -.1)


def test_rectangular_overlap():
    assert measure.overlap([.3, .9], [.2, .3], [.15, .1])['minimum_area_mm2'] == .03
    assert measure.overlap([.3, .9], [.2, .3], [.42, .1])['minimum_area_mm2'] == 0
    with pytest.raises(ValueError):
        measure.overlap([.3, .9], [.2, .3], [math.nan, .1])


def test_thermal_rounding_mirror_and_diagram():
    root = custom.footprint(draft())
    data = measure.measure(root, '3')
    assert data['stencil']['nominal_percent_of_reference_land'] == pytest.approx(59.5708)
    assert data['stencil']['min_axis_web_lower_bound_mm'] == .2
    one, _, window, _, ep = data['pads']
    assert one['xy'] == [-2, 0] and one['radius'] == .05
    assert ep['radius'] == 0 and window['xy'] == [.5, 0] and window['radius'] == .1
    assert one['overrides']['solder_mask_margin'] == .04
    assert ep['overrides']['solder_mask_margin'] == .02
    ElementTree.fromstring(measure.diagram(data))
    root.append(sx.parse('(pad "3" thru_hole circle (at 0.5 0) (size 0.5 0.5) (drill 0.2) (layers "*.Cu"))'))
    assert measure.measure(root, '3')['stencil']['possible_drill_under_paste_xy'] == [[.5, 0]]
    root.append(sx.parse('(solder_paste_margin_ratio -0.1)'))
    with pytest.raises(ValueError, match='expansion'):
        measure.measure(root, '3')


@pytest.mark.parametrize('radius', [-1, 0, 0.41, math.inf])
def test_impossible_window(radius):
    spec = draft()
    spec['footprint']['thermal']['windows'][0][-1] = radius
    with pytest.raises(ValueError):
        custom.footprint(spec)


def test_drill_rotation_and_unhandled_angle():
    pad = sx.parse('(pad "2" thru_hole oval (at 1 2 90) (size 1 2) (drill oval 0.5 1) (layers "*.Cu"))')
    info = measure.pad_info(pad)
    assert info['drill'] == [1, .5] and info['size'] == [2, 1]
    sx.child(pad, 'at')[-1] = '45'
    with pytest.raises(ValueError, match='orthogonal'):
        measure.pad_info(pad)


def test_reference_checks_labels_roles_and_shared_terminals(tmp_path):
    ref = custom.ROOT/'kicad_agents/examples/cad_thermal_contacts.csv'
    sym = custom.symbol(draft())
    counts = measure.measure(custom.footprint(draft()))['physical_number_counts']
    assert measure.compare_contacts(sym, counts, ref) == []
    counts.update(['2', '4'])
    path = tmp_path / 'reference.csv'
    path.write_text(ref.read_text().replace('IN,input', 'IN,output').replace('GND', 'VCC'))
    assert [r['number'] for r in measure.compare_contacts(sym, counts, path)] == ['1', '2', '3', '4']
    path.write_text(ref.read_text() + '\n1,IN,input,1\n')
    with pytest.raises(ValueError, match='repeated'):
        measure.compare_contacts(sym, counts, path)
