"""HMC6343 nominal 9 mm module. Honeywell p. 5 underside transformed to top view."""
PART = "electronic_module_compass_lcc_36_honeywell_hmc6343"
PACKAGE = "honeywell_hmc6343"
BOUNDS = [9., 9., 1.87]
PAGE = 5
MARKING = dict(policy="verified_literal", text="HONEYWELL\nHMC6343",
               maximum_width_mm=5.86, maximum_height_mm=2.16, physical_aspect=True,
               offset_x_mm=.32, offset_y_mm=1.41)
INK = ("plastic", [.30, .30, .29], .46)
MATERIALS = {
    "coating": ("plastic", [.018, .017, .022], .53),
    "substrate": ("plastic", [.028, .076, .045], .49),
    "termination": ("metal", [.78, .75, .70], .29),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def stack(z, height):
        return (cq.Workplane("XY", origin=(0, 0, z))
                .box(9., 9., height, centered=(True, True, False))
                .edges("|Z").fillet(.045))

    yield "substrate", stack(.018, .21).val()
    cap = stack(.228, 1.642).edges(">Z").fillet(.025)
    dot = cq.Workplane("XY", origin=(-3.24, 3.16, 1.86)).circle(.336).extrude(.01)
    yield "coating", cap.cut(dot).val()
    yield "pin_indicator", dot.val()
    for i in range(-4, 5):
        for side in (-4.115, 4.115):
            for x, y, w, h in ((i*.8, side, .34, .57), (side, i*.8, .57, .34)):
                yield "termination", cq.Workplane("XY", origin=(x, y, .009)).box(w, h, .018).val()
