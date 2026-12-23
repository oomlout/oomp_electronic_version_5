import pytest

from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


CASES = [
    ('battery_charger_ic_qfn_20_ep', 'bq24070rhlr', ['VREF', 'STAT1', 'STAT2', 'IN', 'BAT', 'BAT', 'ISET2', 'MODE', 'CE', 'ISET1', 'VSS', 'TS', 'DPPM', 'TMR', 'OUT', 'OUT', 'OUT', 'PG', 'GND', 'GND'], (4.5, 3.5)),
    ('buck_converter_soic_8_ep', 'tps5430ddar', ['BOOT', 'NC', 'NC', 'VSENSE', 'ENA', 'GND', 'VIN', 'PH'], (4.9, 3.9)),
    ('buck_converter_vssop_10', 'tps62000dgsr', ['VIN', 'FC', 'GND', 'PG', 'FB', 'ILIM', 'SYNC', 'EN', 'L', 'PGND'], (3.0, 3.0)),
    ('buck_converter_wson_8_ep_2x2', 'tps62067dsgr', ['PGND', 'SW', 'AGND', 'FB', 'EN', 'PG', 'AVIN', 'PVIN'], (2.0, 2.0)),
    ('charge_pump_regulated_converter_htssop_20_ep', 'tps60110pwpr', ['GND', 'SYNC', 'ENABLE', 'FB', 'OUT', 'C1+', 'IN', 'C1-', 'PGND', 'PGND', 'PGND', 'PGND', 'C2-', 'IN', 'C2+', 'OUT', 'SKIP', 'COM', 'CLK', 'GND'], (6.5, 4.4)),
]


@pytest.mark.parametrize('family,number,names,dimensions', CASES)
def test_datasheet_perimeter_pins_survive_population(family, number, names, dimensions):
    key = f'electronic_ic_power_management_{family}_texas_instruments_{number}'
    part = {}
    unmatched_extras(extras_dict={key: part})
    assert [part['pins'][f'pin_{n}']['name'] for n in range(1, len(names) + 1)] == names
    if dimensions is not None:
        assert part['dimensions_mm'] == {'length': dimensions[0], 'width': dimensions[1]}


@pytest.mark.parametrize('family,number,names,dimensions', CASES)
def test_unverified_power_ics_cannot_use_project_fallback(family, number, names, dimensions):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'texas_instruments', 'taxonomy_15': number,
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert 'exposed-pad' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_guard_does_not_cover_unrelated_ti_part():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'texas_instruments', 'taxonomy_15': 'other_part'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
