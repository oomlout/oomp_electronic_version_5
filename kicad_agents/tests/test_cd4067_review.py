from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_unmatched_extra import main as unmatched_extras


def test_cd4067_numbered_pins_dimensions_and_guard():
    key = 'electronic_ic_logic_16_channel_analog_multiplexer_soic_24_300mil_texas_instruments_cd4067bm96'
    part = {}
    unmatched_extras(extras_dict={key: part})
    names = ['COMMON', '7', '6', '5', '4', '3', '2', '1', '0', 'A', 'B', 'VSS',
             'D', 'C', 'INHIBIT', '15', '14', '13', '12', '11', '10', '9', '8', 'VDD']
    assert [part['pins'][f'pin_{i}']['name'] for i in range(1, 25)] == names
    assert part['dimensions_mm'] == {'length': 15.4, 'width': 7.5}
    part.update(taxonomy_1='electronic', taxonomy_2='ic', taxonomy_14='texas_instruments',
                taxonomy_15='cd4067bm96', kicad={'allow_project_fallback': True})
    add_kicad_details(part)
    assert 'CD4067BM96' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_unrelated_part_does_not_inherit_guard():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'ic',
            'taxonomy_14': 'texas_instruments', 'taxonomy_15': 'unrelated'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
