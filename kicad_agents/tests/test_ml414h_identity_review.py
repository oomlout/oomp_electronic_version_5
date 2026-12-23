from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_ml414h_does_not_reintroduce_unverified_6_8mm_geometry():
    key = 'electronic_battery_coin_cell_6_8_mm_maxell_ml414h'
    part = {'dimensions_mm': {'length': 6.8}, 'pins': {'pin_1': {}},
            'manufacturer': 'Maxell', 'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    for field in ('manufacturer', 'dimensions_mm', 'pins', 'package_drawing'):
        assert field not in part
    assert '4.8 mm' in part['dimension_reference']['notes']


def test_ml414h_disables_unverified_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'battery', 'taxonomy_14': 'maxell',
            'taxonomy_15': 'ml414h', 'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert '4.8 mm' in part['kicad_review_blocked']
