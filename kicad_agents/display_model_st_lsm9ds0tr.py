"""ST DocID024763 Rev 2, table 133 and figure 21, with pin 1 at upper left."""
PART = "electronic_ic_sensor_inertial_measurement_unit_9_axis_lga_24_stmicroelectronics_lsm9ds0tr"
PACKAGE = "st_lsm9ds0tr"
BOUNDS = [4., 4., 1.]
PAGE = 72
MARKING = dict(policy="verified_literal", text="9S0", maximum_width_mm=1.47,
               maximum_height_mm=.55, physical_aspect=True)
INK = ("plastic", [.47, .46, .42], .48)
MATERIALS = {
    "ceramic": ("plastic", [.046, .044, .039], .44),
    "coating": ("plastic", [.018, .020, .024], .46),
    "termination": ("metal", [.72, .63, .43], .34),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for sign in (-1, 1):
        for t in (-1.25, -.75, -.25, .25, .75, 1.25):
            yield "termination", box(1.725*sign, t, 0, .35, .20, .015).val()
            yield "termination", box(t, 1.725*sign, 0, .20, .35, .015).val()
    yield "ceramic", box(0, 0, .015, 4., 4., .145).edges("|Z").fillet(.022).val()
    body = box(0, 0, .16, 4., 4., .84).edges("|Z").fillet(.022).edges(">Z").fillet(.026)
    index = cq.Workplane("XY", origin=(-1.46, 1.42, .992)).circle(.13).extrude(.008)
    yield "coating", body.cut(index).val()
    yield "pin_indicator", index.val()
