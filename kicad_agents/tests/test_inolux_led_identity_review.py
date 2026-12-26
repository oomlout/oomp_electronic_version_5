from working_oomp_populate_kicad import add_kicad_details
from working_oomp_populate_led_extra import main as led_extras


def test_bottom_led_conflict_is_guarded_after_population():
    key = 'electronic_led_1206_bottom_green'
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'led',
            'taxonomy_3': '1206_bottom', 'taxonomy_4': 'green'}
    led_extras(extras_dict={key: part})
    add_kicad_details(part)
    assert part['part_number_manufacturer'] == 'IN-S126ATG'
    assert 'top-emitting' in part['dimension_reference']['notes']
    assert [part['pins'][f'pin_{n}']['name'] for n in (1, 2)] == ['K', 'A']
    assert 'conflicts' in part['kicad_assembly_note']
    assert part['kicad']['symbol'] == 'Device:LED'
    assert not part['kicad']['machine_solder'] and not part['kicad']['hand_solder']
    assert not part['kicad']['allow_project_fallback']


def test_unrelated_led_does_not_inherit_guard():
    part = {'taxonomy_1': 'electronic', 'taxonomy_2': 'led',
            'taxonomy_3': '1206', 'taxonomy_4': 'green'}
    add_kicad_details(part)
    assert 'kicad_review_blocked' not in part
