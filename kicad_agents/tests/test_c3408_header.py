from working_oomp_populate_connector_extra import main as connector_extras
from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_svg import add_svg_details


def test_c3408_dimensions_survive_repopulation_and_prevent_fallback():
    key = 'electronic_connector_header_1_27_mm_pitch_through_hole_50_pin'
    part = dict(taxonomy_1='electronic', taxonomy_2='connector', taxonomy_3='header',
                taxonomy_4='1_27_mm_pitch', taxonomy_5='through_hole', taxonomy_6='50_pin',
                kicad={'allow_project_fallback': True})
    connector_extras(extras_dict={key: part})
    for _ in range(2):
        add_svg_details(part)
        add_kicad_details(part)
        assert part['dimensions_mm'] == {'length': 63.50, 'width': 2.35}
        dims = part['header_dimensions_mm']
        assert dims['pin_pitch'] == 1.27
        assert dims['pin_pitch'] * 50 == dims['plastic_length'] == 63.5
        assert dims['pin_length_post'] + dims['plastic_height'] + dims['pin_length_tail'] == 7.2
        assert 'C3408' in part['dimension_reference']['document']
        assert 'C3408' in part['kicad_assembly_note']
        assert part['kicad']['symbol'] == 'Connector_Generic:Conn_01x50'
        assert not part['kicad']['machine_solder'] and not part['kicad']['hand_solder']
        assert part['kicad']['allow_project_fallback'] is False


def test_c3408_hold_does_not_cover_254_header():
    part = dict(taxonomy_1='electronic', taxonomy_2='connector', taxonomy_3='header',
                taxonomy_4='2_54_mm_pitch', taxonomy_5='through_hole', taxonomy_6='50_pin')
    add_kicad_details(part)
    assert 'C3408' not in part.get('kicad_review_blocked', '')
