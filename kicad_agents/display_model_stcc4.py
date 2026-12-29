"""Sensirion STCC4 D1 figs.3 and 5. Top view, pin one at upper left."""
PART = "electronic_ic_sensor_gas_carbon_dioxide_lga_8_sensirion_stcc4_d_r3"
PACKAGE = "stcc4_lga_8"
BOUNDS = [3., 4., 1.17]
PAGE = 15
MARKING = dict(policy="verified_literal", text="STCC4", physical_aspect=True,
               maximum_width_mm=1.22, maximum_height_mm=.29,
               offset_x_mm=.184, offset_y_mm=1.08)
INK = ("plastic", [.064, .060, .055], .56)
MATERIALS = {"coating": ("metal", [.71, .68, .64], .34),
             "termination": ("metal", [.8, .59, .23], .32),
             "substrate": ("plastic", [.042, .077, .064], .44),
             "membrane": ("plastic", [.87, .78, .51], .73),
             "pin_indicator": INK}


def solids():
    import cadquery as cq

    def block(w, d, z, h):
        return cq.Workplane("XY", origin=(0, 0, z)).rect(w, d).extrude(h)

    centres = [(-1.025, 1.15), (-1.025, 0.), (-1.025, -1.15), (0., -1.525),
               (1.025, -1.15), (1.025, 0.), (1.025, 1.15), (0., 1.525)]
    for i, (x, y) in enumerate(centres):
        pad = block(.65, .65, 0, .02)
        if not i:
            pad = pad.edges("|Z and <X and >Y").chamfer(.2)
        yield "termination", pad.translate((x, y, 0)).val()
    yield "substrate", block(3., 4., .02, .21).val()
    rim = block(2.64, 3.64, .23, .095).edges("|Z").fillet(.18)
    cap = block(2.51, 3.51, .325, .755).edges("|Z").fillet(.24).edges(">Z").fillet(.22)
    dot = cq.Workplane("XY", origin=(-.63, 1.08, 1.065)).circle(.145).extrude(.015)
    yield "coating", cap.union(rim).cut(dot).val()
    yield "pin_indicator", dot.val()
    cover = block(1.6, 1.6, 1.08, .09).edges("|Z").fillet(.092).edges(">Z").fillet(.02)
    yield "membrane", cover.translate((0, -.5, 0)).val()
