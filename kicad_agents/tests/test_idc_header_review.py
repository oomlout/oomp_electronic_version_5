import pytest

from working_oomp_populate_kicad import add_kicad_details


@pytest.mark.parametrize('pitch,count', [
    ('2_54_mm_pitch', 'dual_row_10_pin'), ('2_54_mm_pitch', 'dual_row_16_pin'),
    ('2_54_mm_pitch', 'dual_row_20_pin'), ('2_mm_pitch', 'dual_row_10_pin'),
])
def test_header_fallback_is_disabled_until_reviewed(pitch, count):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
            'taxonomy_3': 'idc_box_header', 'taxonomy_4': pitch,
            'taxonomy_5': 'through_hole', 'taxonomy_6': count,
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert 'keyed pin numbering' in part['kicad_review_blocked']
    assert not part['kicad']['allow_project_fallback']


def test_unrelated_connector_does_not_inherit_guard():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
            'taxonomy_3': 'idc_box_header', 'taxonomy_4': '2_mm_pitch',
            'taxonomy_5': 'through_hole', 'taxonomy_6': 'dual_row_20_pin'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part


@pytest.mark.parametrize('pitch,columns,code,length,width', [
    ('2_54', 5, 'C5665', 20.30, 9.00),
    ('2_54', 8, 'C3406', 27.92, 9.00),
    ('2_54', 10, 'C3405', 33.02, 8.90),
    ('2', 5, 'C5661', 17.30, 5.50),
])
def test_idc_display_uses_contact_count_and_preserves_purchase(pitch, columns, code, length, width):
    from working_oomp_metadata import readable_name
    from working_oomp_populate_connector_extra import main
    key = f'electronic_connector_idc_box_header_{pitch}_mm_pitch_through_hole_dual_row_{columns * 2}_pin'
    part = dict(taxonomy_1='electronic', taxonomy_2='connector', taxonomy_3='idc_box_header',
                taxonomy_4=pitch + '_mm_pitch', taxonomy_5='through_hole', taxonomy_6=f'dual_row_{columns * 2}_pin')
    main(extras_dict={key: part})
    assert part['part_number_jlcpcb'] == code
    assert f'2×{columns},' in readable_name(part)
    if columns != 5:
        assert '2×5' not in readable_name(part)
        assert '2×5' in part['part_number_manufacturer']
    assert part['dimensions_mm'] == dict(length=length, width=width)


@pytest.mark.parametrize('suffix,held', [('ndr_420_315_8p', True), ('other', False)])
def test_ndr_hold_is_specific(suffix, held):
    part = dict(taxonomy_1='electronic', taxonomy_2='crystal', taxonomy_3='smd_5050_8p',
                taxonomy_4='surface_mount', taxonomy_5='saw_resonator',
                taxonomy_14='made_in_china', taxonomy_15=suffix)
    add_kicad_details(part)
    assert ('C2275' in part.get('kicad_review_blocked', '')) == held
    if held:
        assert part['kicad']['allow_project_fallback'] is False
