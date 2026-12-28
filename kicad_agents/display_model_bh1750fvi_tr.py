"""BH1750FVI-TR Nominal display model in millimetres."""
PART = "electronic_ic_sensor_ambient_light_wsof_6_rohm_bh1750fvi_tr"
PACKAGE = "bh1750fvi_tr"
BOUNDS = [3, 1.6, 0.75]
PAGE = 14
INK = ("plastic", [.45, .44, .43], .47)
MARKING = dict(policy="verified_literal", text="A\nA", physical_aspect=True,
               maximum_width_mm=0.18, maximum_height_mm=0.57,
               offset_x_mm=-0.92, offset_y_mm=0.17)
MATERIALS = {
    "substrate": ("plastic", [.035, .033, .029], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("plastic", [.012, .014, .022], .22),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for sign in (-1, 1):
        for y in (-.5, 0, .5):
            yield "termination", box(sign*1.35, y, 0, .3, .22, .145).val()
    resin = box(0, 0, .145, 2.6, 1.6, .605).edges("|Z").fillet(.055)
    yield "coating", resin.edges(">Z").chamfer(.028).val()
    yield "substrate", box(0, 0, .025, 2.35, 1.45, .12).val()
