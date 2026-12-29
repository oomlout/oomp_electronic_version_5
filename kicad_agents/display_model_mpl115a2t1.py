"""NXP SOT1769-1, vent at the pin 4/5 end per drawing Fig. 7."""
PART = "electronic_ic_sensor_pressure_lga_8_nxp_mpl115a2t1"
PACKAGE = "mpl115a2t1"
BOUNDS = [3., 5., 1.20]
PAGE = 14
MATERIALS = {
    "board": ("plastic", [.014, .018, .024], .45),
    "coating": ("metal", [.63, .64, .61], .36),
    "termination": ("metal", [.79, .55, .18], .3),
    "die": ("metal", [.27, .092, .035], .24),
}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "board", block(0, 0, .04, 3., 5., .20).val()
    for x in (-1., 1.):
        for y in (1.875, .625, -.625, -1.875):
            yield "termination", block(x, y, 0, .8, .5, .04).val()
    lid = block(0, 0, .24, 2.65, 4.65, .96).edges("|Z").fillet(.24).edges(">Z").fillet(.20)
    cavity = block(0, 0, .23, 2.43, 4.43, .86).edges("|Z").fillet(.14).edges(">Z").fillet(.10)
    vent = cq.Workplane("XY", origin=(0, -1.20, 1.)).circle(.5).extrude(.3)
    yield "coating", lid.cut(cavity).cut(vent).val()
    yield "die", block(0, -1.2, .24, 1.42, 1.45, .25).val()
