"""Digi XBee 3 Micro. Inches converted per 90001543, pp. 34–35 and 98."""
PART = "electronic_module_zigbee_xbee_3_micro_digi_international_xb3_24acm_j"
PACKAGE = "digi_xb3_24acm_j"
PAGE = 35
BOUNDS = [13.5636, 19.304, 2.2098]
MARKING = dict(policy="verified_literal", text="XB3-24ACM-J", rotation_degrees=270,
               physical_aspect=True, maximum_width_mm=5.9, maximum_height_mm=.72,
               offset_x_mm=-.25, offset_y_mm=.25)
INK = ("plastic", [.021, .021, .024], .43)
MATERIALS = {
    "coating": ("plastic", [.89, .88, .84], .48),
    "board": ("plastic", [.015, .020, .027], .4),
    "termination": ("metal", [.91, .64, .22], .28),
    "shield": ("metal", [.65, .62, .56], .3),
    "insulator": ("plastic", [.75, .73, .64], .43),
}

from kicad_agents.display_model_digi_xb3_24aum_j import module


def solids():
    yield from module(True)
