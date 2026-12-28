"""HTS221TR Nominal display model in millimetres."""
PART = "electronic_ic_sensor_humidity_temperature_hlga_6_stmicroelectronics_hts221tr"
PACKAGE = "hts221tr"
BOUNDS = [2, 2, 0.9]
PAGE = 29
MATERIALS = {
    "substrate": ("plastic", [.035, .033, .029], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("metal", [.72, .70, .66], .27),
    "sensor": ("plastic", [.11, .12, .10], .25),
    "pin_indicator": ("metal", [.82, .59, .23], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w, d, height = BOUNDS
    base = box(0, 0, .02, w, d, .22).edges("|Z").chamfer(.08)
    yield "substrate", base.val()
    for sign in (-1, 1):
        for y in (-0.5, 0.5):
            yield "termination", box(sign*0.75, y, 0, 0.3, 0.35, .02).val()
        for x in (0,):
            yield "termination", box(x, sign*0.75, 0, 0.35, 0.3, .02).val()
    yield "pin_indicator", box(-.84, .68, .24, .12, .12, .01).val()
    shell = box(0, 0, .24, 1.92, 1.92, .66).edges("|Z").fillet(.055)
    window = box(-.055, -.34, .52, .35, .32, .44)
    yield "coating", shell.cut(window).cut(box(-.83, .68, .23, .18, .19, .72)).val()
    yield "sensor", box(-.055, -.34, .52, .35, .32, .03).val()
