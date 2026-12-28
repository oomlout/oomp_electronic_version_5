"""ST DocID022116 Rev 2, Fig. 21. Top view, pin one at upper left."""
PART = "electronic_ic_sensor_gyroscope_lga_16_stmicroelectronics_l3gd20tr"
PACKAGE = "l3gd20tr"
BOUNDS = [4, 4, 1]
PAGE = 42
MARKING = dict(policy="verified_literal", text="AGD2", physical_aspect=True,
               maximum_width_mm=2.36, maximum_height_mm=.47, offset_x_mm=.36, offset_y_mm=1.02)
INK = ("plastic", [.45, .43, .39], .47)
MATERIALS = {
    "coating": ("plastic", [.017, .019, .023], .47),
    "ceramic": ("plastic", [.033, .032, .039], .42),
    "termination": ("metal", [.74, .63, .45], .34),
    "pin_indicator": ("plastic", [.43, .42, .38], .44),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w, d, h = BOUNDS
    for sign in (-1, 1):
        for i in range(4):
            y = (i - 1.5)*0.65
            yield "termination", box(sign*1.75, y, 0, 0.4, 0.3, .015).val()
        for i in range(4):
            x = (i - 1.5)*0.65
            yield "termination", box(x, sign*1.75, 0, 0.3, 0.4, .015).val()
    yield "ceramic", box(0, 0, .015, w, d, .185).edges("|Z").fillet(.023).val()
    body = box(0, 0, .20, w, d, h-.2).edges("|Z").fillet(.023).edges(">Z").fillet(.025)
    dot = cq.Workplane("XY", origin=(-w*.366, d*.37, h-.01)).circle(.15).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
