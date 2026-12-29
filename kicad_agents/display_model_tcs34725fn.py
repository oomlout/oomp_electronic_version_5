"""ams FN6. Top view of figure 37. Array position from the top and end views."""
PART = "electronic_ic_sensor_color_light_dfn_6_ams_tcs34725fn"
PACKAGE = "tcs34725fn"
BOUNDS = [2., 2.4, .65]
PAGE = 30
MATERIALS = {
    "coating": ("lens", [.94, .96, .98], .05),
    "ceramic": ("metal", [.32, .24, .15], .28),
    "termination": ("metal", [.74, .71, .64], .22),
    "pin_indicator": ("metal", [.065, .05, .13], .14),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, .002, 2., 2.4, .648).edges("|Z").fillet(.025)
    for sign in (-1, 1):
        for i in (-1, 0, 1):
            foot = box(sign*.625, i*.65, 0, .75, .30, .203)
            if (sign, i) != (-1, 1):
                foot = foot.edges("|Z and " + ("<X" if sign > 0 else ">X")).fillet(.149)
            body = body.cut(foot)
            yield "termination", foot.val()

    die = box(.04, 0, .205, .88, 1.91, .086)
    body = body.cut(die)
    yield "ceramic", die.val()
    for i in range(3):
        for j in range(4):
            pixel = box(-1+.877+(i+.5)*.123, 1.2-.871-(j+.5)*.1015, .291, .117, .096, .004)
            body = body.cut(pixel)
            yield "pin_indicator", pixel.val()
    yield "coating", body.val()
