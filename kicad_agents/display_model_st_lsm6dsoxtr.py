"""ST DS12814 Rev 3 figure 28, LGA-14L with top-view pin 1 at upper left."""
PART = "electronic_ic_sensor_inertial_measurement_unit_6_axis_lga_14_stmicroelectronics_lsm6dsoxtr"
PACKAGE = "st_lsm6dsoxtr"
BOUNDS = [3., 2.5, .83]
PAGE = 175
MARKING = dict(policy="verified_literal", text="S4", maximum_width_mm=.61,
               maximum_height_mm=.32, physical_aspect=True, offset_x_mm=-.48)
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
            land = box(1.1625*sign,y,0,.475,.25,.015)
            if sign == -1 and y == .75:
                land = land.edges("|Z and >X and <Y").chamfer(.075)
            yield "termination", land.val()
        for x in (-.5, 0., .5):
            yield "termination", box(x,sign*.9125,0,.25,.475,.015).val()
    yield "ceramic", box(0,0,.015,3.,2.5,.135).edges("|Z").fillet(.022).val()
    body = box(0,0,.15,3.,2.5,.68).edges("|Z").fillet(.022).edges(">Z").fillet(.026)
    index = cq.Workplane("XY", origin=(-1.12,.93,.822)).circle(.125).extrude(.008)
    yield "coating", body.cut(index).val()
    yield "pin_indicator", index.val()
