from pathlib import Path

import pytest

from kicad_agents import cad_custom as custom, cad_measure as measure, kicad_sexpr as sx
import working_oomp_populate_kicad_reviewed as reviewed
import zcode_part_details as intake


TPS = 'electronic_ic_power_management_buck_converter_soic_8_ep_texas_instruments_tps5430ddar'
ADS = 'electronic_ic_converter_analog_to_digital_converter_wqfn_16_texas_instruments_ads7128irter'
PRTR = 'electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115'
CBT = 'electronic_ic_logic_10_bit_fet_bus_switch_tssop_24_texas_instruments_sn74cbt3384apwrg4'


@pytest.mark.parametrize('key,reference,xy,size,ep,coverage', [
    (TPS, 'tps5430', [-2.7, -1.905], [1.55, 0.6], '9', 100),
    (ADS, 'ads7128', [-1.4, -0.75], [0.6, 0.24], '17', 85.0466),
    (PRTR, 'prtr5v0u2f', [-0.3375, -0.5], [0.325, 0.27], None, None),
    (CBT, 'sn74cbt3384a', [-2.9, -3.575], [1.5, 0.45], None, None),
])
def test_drawing_vs_generated_files(key, reference, xy, size, ep, coverage):
    directory = custom.ROOT / 'parts' / key / 'data/kicad'
    fp = sx.parse((directory / 'machine_solder' / (key + '.kicad_mod')).read_text(encoding='utf8'))
    lib = sx.parse((directory / (key + '.kicad_sym')).read_text(encoding='utf8'))
    contacts = Path(__file__).parent / 'fixtures/post_b1' / (reference + '.csv')
    data = measure.measure(fp, ep)
    assert not measure.compare_contacts(sx.child(lib, 'symbol'), data['physical_number_counts'], contacts)
    one = next(p for p in data['pads'] if p['number'] == '1')
    assert one['xy'] == xy and one['size'] == size
    assert one['overrides']['solder_mask_margin'] == 0.05
    if ep:
        stencil = data['stencil']
        assert stencil['nominal_percent_of_reference_land'] == coverage
        assert stencil['drills_to_review'] == 0 and stencil['aperture_count'] == 1
        if key == TPS:
            assert stencil['front_copper_rectangles'] == [[2.95, 4.9]]
            assert stencil['reference_land'] == [2.6, 3.1]


@pytest.mark.parametrize('key', [ADS, PRTR])
def test_intake_guard(key):
    part = intake.read_definition(custom.ROOT / 'config/zcode_part_details' / key / 'working.yaml')
    for extra in (dict(part_number_manufacturer='wrong'), dict(kicad_pin_remap={'1': '2'}),
                  dict(kicad={**part['kicad'], 'hand_solder': 'Wrong:Land'})):
        with pytest.raises(ValueError, match='exact order'):
            intake.check_reviewed_intake(key, {**part, **extra})
    pins = part['pins']
    pins['pin_1'], pins['pin_2'] = pins['pin_2'], pins['pin_1']
    with pytest.raises(ValueError, match='check pin 1'):
        intake.check_reviewed_intake(key, part)


@pytest.mark.parametrize('key', [TPS, CBT])
def test_legacy_guard(key):
    order, code = reviewed.CUSTOM_ORDERS[key]
    part = dict(part_number_manufacturer=order, part_number_lcsc=code)
    row = reviewed.reviewed_masters()[key]
    selection = {k: row[k] for k in custom.KINDS}
    selection['allow_project_fallback'] = False
    reviewed.verify_ordered_masters(key, part, selection)
    with pytest.raises(ValueError):
        reviewed.verify_ordered_masters(key, dict(part, part_number_lcsc='wrong'), selection)
    with pytest.raises(ValueError):
        reviewed.verify_ordered_masters(key, part, dict(selection, machine_solder='Wrong:Land'))


@pytest.mark.parametrize('bad', [
    dict(mask_opening=[3, 3]), dict(mask_opening=[0, 2]), dict(mask_margin=0.05),
    dict(windows=[[0, 0, 2.65, 3.1]]),
])
def test_mask_opening_rejects_bad_recipe(bad):
    spec = custom.recipe(TPS)
    spec['footprint']['thermal'].update(bad)
    with pytest.raises(ValueError):
        custom.footprint(spec)


def test_masked_copper_cannot_hide_extra_paste():
    fp = custom.footprint(custom.recipe(TPS))
    fp.append(sx.parse('(pad "" smd rect (at 0 2) (size 1 0.2) (layers "F.Paste"))'))
    with pytest.raises(ValueError, match='Paste crosses'):
        measure.measure(fp, '9')


def test_worker_output_isolation():
    assert custom.research_directory() == custom.ROOT / 'tmp/cad_research'
    assert custom.research_directory(4) == custom.ROOT / 'tmp/cad_swarm/agent_04'
    assert len({custom.research_directory(n) for n in range(1, 21)}) == 20
    for worker in (0, 21, True, '../'):
        with pytest.raises(ValueError):
            custom.research_directory(worker)
