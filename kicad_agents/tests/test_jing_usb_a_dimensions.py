from working_oomp_populate_connector_extra import main as connector_extras
from working_oomp_populate_svg import add_svg_details, get_dimensions_mm


def test_jing_dimensions_survive_both_population_stages():
    prefix = 'electronic_connector_usb_a_through_hole_'
    variants = {
        '4_pin_jing_extension_of_the_electronic_co_902_131a1011d10100': (14.4, 14.1, 4),
        '4_pin_right_angle_jing_extension_of_the_electronic_co_901_211a1021d10100': (14.4, 14.1, 4),
        '4_pin_right_angle_jing_extension_of_the_electronic_co_902_131a1021d10100': (14.4, 14.1, 4),
        '4_pin_right_angle_jing_extension_of_the_electronic_co_903_232a1011d10100': (14.4, 13.6, 4),
        '8_pin_right_angle_jing_extension_of_the_electronic_co_907_111a1012d10200': (14.6, 17.3, 8),
    }
    parts = {}
    for suffix in variants:
        parts[prefix + suffix] = {
            'taxonomy_2': 'connector', 'taxonomy_3': 'usb_a',
            'taxonomy_14': 'jing_extension_of_the_electronic_co',
            'taxonomy_15': suffix.split('electronic_co_')[1],
            'connector_dimensions_mm': {'contact_count': 4, 'body_depth': 10.6},
        }
    for part in parts.values():
        add_svg_details(part)
    connector_extras(extras_dict=parts)
    for suffix, (width, depth, count) in variants.items():
        part = parts[prefix + suffix]
        add_svg_details(part)
        add_svg_details(part)
        assert part['dimensions_mm'] == {'length': width, 'width': depth}
        assert part['connector_dimensions_mm'] == {
            'overall_width': width, 'body_depth': depth, 'contact_count': count,
        }


def test_hro_and_912_geometry_are_not_usb_family_defaults():
    for kind in ('usb_a', 'usb_c'):
        part = {'taxonomy_2': 'connector', 'taxonomy_3': kind,
                'taxonomy_14': 'unrelated', 'taxonomy_15': 'other'}
        assert get_dimensions_mm(part) not in (
            {'length': 14.3, 'width': 10.6}, {'length': 8.94, 'width': 7.35},
        )
        add_svg_details(part)
        assert 'connector_dimensions_mm' not in part
