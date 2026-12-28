"""TE MS8607, June 2017 p. 19. Top view, pin one upper left."""
PART = "electronic_ic_sensor_pressure_humidity_temperature_qfn_8_te_connectivity_ms860702ba01_50"
PACKAGE = "ms860702ba01_50"
BOUNDS = [3, 5, .95]
PAGE = 19
MARKING = dict(policy="verified_literal", text="MEAS\n8607", physical_aspect=True,
               maximum_width_mm=1.21, maximum_height_mm=.61,
               rotation_degrees=270, offset_x_mm=.24)
INK = ("metal", [.31, .29, .27], .54)
MATERIALS = {
    "substrate": ("plastic", [.09, .29, .12], .43),
    "termination": ("metal", [.85, .65, .28], .27),
    "coating": ("metal", [.67, .65, .61], .39),
    "pin_indicator": ("metal", [.42, .41, .40], .51),
    "cavity": ("plastic", [.009, .008, .009], .55),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "substrate", box(0, 0, .018, 3, 5, .282).val()
    for sign in (-1, 1):
        for i in range(4):
            yield "termination", box(sign*1.025, (i-1.5)*1.25, 0, .9, .5, .018).val()
        for end in (-1, 1):
            yield "termination", box(sign*1.36, end*2.36, .30, .20, .20, .01).val()
    lid = box(0, 0, .30, 2.7, 4.7, .14).edges("|Z").fillet(.39)
    cover = box(0, 0, .44, 2.46, 4.46, .51).edges("|Z").fillet(.37).edges(">Z").fillet(.10)
    lid = lid.union(cover)
    for sign in (-1, 1):
        bore = cq.Workplane("XY", origin=(sign*.65, sign*1.65, .44)).circle(.25)
        lid = lid.cut(bore.extrude(.55))
        yield "cavity", cq.Workplane("XY", origin=(sign*.65, sign*1.65, .44)).circle(.25).extrude(.32).val()
    mark = cq.Workplane("XY", origin=(-.32, 1.06, .93)).circle(.18).extrude(.02)
    yield "coating", lid.cut(mark).val()
    yield "pin_indicator", mark.val()
