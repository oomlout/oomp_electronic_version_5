"""ST DS12606 Rev 7 fig. 9 rotated clockwise to put pin 1 upper left."""
PART = "electronic_ic_sensor_temperature_udfn_6_stmicroelectronics_stts22htr"
PACKAGE = "stts22htr"
BOUNDS = [2., 2., .50]
PAGE = 21
MATERIALS = {
    "coating": ("plastic", [.018, .018, .024], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": ("plastic", [.39, .38, .33], .48),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, .015, 2., 2., .485).edges("|Z").fillet(.025).edges(">Z").fillet(.018)
    for sign in (-1, 1):
        for y in (-.65, 0, .65):
            pad = box(sign*.80, y, 0, .40, .25, .09)
            pad = pad.edges("|Z and " + ("<X" if sign == 1 else ">X")).fillet(.114)
            body = body.cut(pad)
            yield "termination", pad.val()
    yield "termination", box(0, 0, 0, .65, 1.45, .015).edges("|Z and <X and >Y").chamfer(.20).val()
    dot = cq.Workplane("XY", origin=(-.69, .69, .493)).circle(.093).extrude(.007)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
