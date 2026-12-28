"""Knowles SPW2430HR5H-B top port, production code S only."""
PART = "electronic_sensor_microphone_analog_top_port_lga_4_knowles_spw2430hr5h_b"
PACKAGE = "spw2430hr5h_b"
BOUNDS = [2.50, 3.10, 1.00]
PAGE = 7
MARKING = dict(policy="verified_literal", text="S", physical_aspect=True,
               rotation_degrees=270, offset_x_mm=.35, maximum_width_mm=.30, maximum_height_mm=.36)
INK = ("plastic", [.019, .018, .017], .54)
MATERIALS = {
    "coating": ("metal", [.62, .60, .57], .32),
    "termination": ("metal", [.85, .53, .18], .31),
    "substrate": ("plastic", [.039, .06, .038], .44),
    "port": ("plastic", [.009, .008, .011], .62),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-.675, .675):
        for y in (-1.095, 1.095):
            yield "termination", box(x, y, 0, .90, .66, .024).val()
    yield "substrate", box(0, 0, .024, 2.50, 3.10, .206).edges("|Z").fillet(.035).val()
    cap = box(0, 0, .23, 2.14, 2.74, .77).edges("|Z").fillet(.28).edges(">Z").fillet(.25)
    hole = cq.Workplane("XY", origin=(0, .56, .81)).circle(.225).extrude(.21)
    yield "coating", cap.cut(hole).val()
    yield "port", cq.Workplane("XY", origin=(0, .56, .81)).circle(.225).extrude(.02).val()
