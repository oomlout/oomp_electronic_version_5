from working_oomp_populate_unmatched_extra import main as unmatched_extras
from working_oomp_populate_kicad import add_kicad_details


def test_ant3216_metadata_preserves_feed_and_solder_distinction():
    key = 'electronic_antenna_3216_surface_mount_ceramic_yageo_ant3216ll00r2400a'
    part = {'pins': {'pin_1': {}}, 'package_drawing': {'unverified': True}}
    unmatched_extras(extras_dict={key: part})
    assert part['dimensions_mm'] == {'length': 3.2, 'width': 1.6, 'height': 1.2}
    assert 'S1 is the feed; S2 is a soldering point' in part['dimension_reference']['notes']
    assert 'pins' not in part
    assert 'package_drawing' not in part


def test_ant3216_disables_unverified_fallback():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'antenna',
            'taxonomy_14': 'yageo', 'taxonomy_15': 'ant3216ll00r2400a',
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert not part['kicad']['allow_project_fallback']
    assert 'RF layout' in part['kicad_review_blocked']
