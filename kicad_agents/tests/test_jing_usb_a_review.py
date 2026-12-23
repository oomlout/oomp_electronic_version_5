import pytest

from working_oomp_populate_kicad import add_kicad_details


@pytest.mark.parametrize(('vendor', 'number'), [
    ('shenzhen_jing_tuo_jin_electronics', '912121a2023s10100'),
    ('jing_extension_of_the_electronic_co', '902_131a1011d10100'),
    ('jing_extension_of_the_electronic_co', '901_211a1021d10100'),
    ('jing_extension_of_the_electronic_co', '902_131a1021d10100'),
    ('jing_extension_of_the_electronic_co', '903_232a1011d10100'),
    ('jing_extension_of_the_electronic_co', '907_111a1012d10200'),
])
def test_jing_usb_a_requires_verified_mounting_and_mapping(vendor, number):
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'connector',
            'taxonomy_3': 'usb_a', 'taxonomy_14': vendor, 'taxonomy_15': number,
            'kicad': {'allow_project_fallback': True}}
    add_kicad_details(part)
    assert 'numbered contact mapping' in part['kicad_review_blocked']
    assert part['kicad']['allow_project_fallback'] is False
