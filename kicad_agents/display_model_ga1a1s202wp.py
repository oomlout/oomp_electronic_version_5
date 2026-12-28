"""GA1A1S202WP Nominal display model in millimetres."""
PART = "electronic_ic_sensor_ambient_light_smd_4_sharp_ga1a1s202wp"
PACKAGE = "ga1a1s202wp"
BOUNDS = [2, 1.6, 0.6]
PAGE = 6
MATERIALS = {
    "substrate": ("plastic", [.035, .033, .029], .43),
    "termination": ("metal", [.86, .59, .17], .32),
    "coating": ("plastic", [.14, .11, .105], .19),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-.7, .7):
        for y in (-.5, .5):
            yield "termination", box(x, y, 0, .4, .4, .02).val()
    yield "substrate", box(0, 0, .02, 2, 1.6, .18).val()
    lid = box(0, 0, .2, 1.93, 1.53, .40).edges("|Z").fillet(.032)
    step = box(0, .75, .49, 2, .28, .16)
    optic = cq.Workplane("XY", origin=(-.23, 0, .58)).circle(.24).extrude(.02)
    yield "coating", lid.cut(step).cut(optic).val()
    yield "substrate", optic.val()
