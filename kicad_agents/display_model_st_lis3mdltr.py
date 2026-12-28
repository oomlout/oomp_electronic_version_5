"""ST DocID024204 Rev 6 p.31 VFLGA. Pin one upper left in top view."""
PART = "electronic_ic_sensor_magnetometer_3_axis_lga_12_stmicroelectronics_lis3mdltr"
PACKAGE = "st_lis3mdltr"
BOUNDS = [2., 2., .985]
PAGE = 31
MARKING = dict(policy="verified_literal", text="M\nD\nL", maximum_width_mm=.32,
               maximum_height_mm=1.10, physical_aspect=True, offset_x_mm=-.44)
INK = ("plastic", [.44, .43, .37], .48)
MATERIALS = {
    "ceramic": ("plastic", [.046, .044, .039], .44),
    "coating": ("plastic", [.018, .020, .024], .46),
    "termination": ("metal", [.72, .63, .43], .34),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True, True, False))

    for sign in (-1, 1):
        for y in (-.75, -.25, .25, .75):
            land = box(.7875*sign,y,0,.275,.25,.015)
            if sign == -1 and y == .75:
                land = land.edges("|Z and >X and <Y").chamfer(.075)
            yield "termination", land.val()
        for x in (-.25,.25):
            yield "termination", box(x,sign*.7875,0,.25,.275,.015).val()
    yield "ceramic", box(0,0,.015,2.,2.,.185).edges("|Z").fillet(.022).val()
    body = box(0,0,.20,2.,2.,.785).edges("|Z").fillet(.022).edges(">Z").fillet(.026)
    index = cq.Workplane("XY", origin=(-.73,.73,.977)).circle(.125).extrude(.008)
    yield "coating", body.cut(index).val()
    yield "pin_indicator", index.val()
