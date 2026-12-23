from working_oomp_populate_led_extra import main as led_extras
from kicad_agents.kicad_library_agent import Masters, sx


def test_worldsemi_order_and_contact_functions():
    key = 'electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w'
    part = {}
    led_extras(extras_dict={key: part})
    assert part['part_number_manufacturer'] == 'WS2812B-B/W'
    assert part['part_number_lcsc'] == 'C114586'
    assert [part['pins'][f'pin_{n}']['name'] for n in range(1, 5)] == [
        'vdd', 'data_out', 'gnd', 'data_in']
    assert part['dimensions_mm'] == {'length': 5.0, 'width': 5.0, 'height': 1.57}


def test_worldsemi_official_footprint_matches_recommended_land_centres():
    master = Masters()
    path = master.footprint_path('LED_SMD:LED_WS2812B_PLCC4_5.0x5.0mm_P3.2mm')
    footprint = sx.parse(path.read_text(encoding='utf8'))
    pads = {str(p[1]): (tuple(float(x) for x in sx.child(p, 'at')[1:3]),
                         tuple(float(x) for x in sx.child(p, 'size')[1:3]))
            for p in sx.children(footprint, 'pad')}
    assert pads == {'1': ((-2.45, -1.65), (1.5, 0.9)),
                    '2': ((-2.45, 1.65), (1.5, 0.9)),
                    '3': ((2.45, 1.65), (1.5, 0.9)),
                    '4': ((2.45, -1.65), (1.5, 0.9))}
