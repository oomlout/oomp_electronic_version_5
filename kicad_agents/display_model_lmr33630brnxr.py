"""TI RNX0012C VQFN-HR. SW 12 runs from the top edge inward."""
PART = "electronic_ic_power_management_buck_converter_vqfn_hr_12_texas_instruments_lmr33630brnxr"
PACKAGE = "rnx0012c"
PAGE = 41
BOUNDS = [2., 3., .9]
MARKING = dict(policy="verified_literal", text="33630B", physical_aspect=True,
               rotation_degrees=270, maximum_width_mm=1.87, maximum_height_mm=.36,
               offset_x_mm=.48, offset_y_mm=-.27)
INK = ("plastic", [.46, .45, .42], .48)
MATERIALS = {
    "coating": ("plastic", [.025, .024, .027], .47),
    "termination": ("metal", [.76, .74, .70], .27),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, .025, 2., 3., .875).edges("|Z").fillet(.038).edges(">Z").fillet(.028)
    for sign in (-1, 1):
        for y in (1.125, .475, -.175, -.675):
            land = box(.80*sign, y, 0, .4, .25, .13)
            if sign != -1 or y != 1.125:
                land = land.edges("|Z and " + ("<X" if sign == 1 else ">X")).fillet(.119)
            body = body.cut(land)
            yield "termination", land.val()
    for x in (-.50, 0, .50):
        land = box(x, -1.30, 0, .25, .40, .13).edges("|Z and >Y").fillet(.119)
        body = body.cut(land)
        yield "termination", land.val()
    switch = box(0, .6875, 0, .25, 1.625, .13)
    yield "termination", switch.val()
    dot = cq.Workplane("XY", origin=(-.48, .70, .892)).circle(.078).extrude(.008)
    yield "coating", body.cut(switch).cut(dot).val()
    yield "pin_indicator", dot.val()
