"""Reference model retained for historical rendering commands."""

from helper.three_d.common import inspect


def action():
    return inspect("three_d/harwin_housing", "electronic_connector_header_2_54_mm_pitch_housing_1_pin_black_harwin_m20_1060100")


def geometry(part_id):
    if part_id not in ('electronic_connector_header_2_54_mm_pitch_housing_1_pin_black_harwin_m20_1060100',):
        raise ValueError("Unsupported reference geometry")
    from helper.three_d.reviewed import checked_step
    source = checked_step(part_id, "a6210391bd3abefb476e882b58964b06dbd9fe51d4b3ef091bd59146641207f3")
    from .geometry import build

    return build(source, [2.74, 14.0, 2.5])
