"""TSMP96000TT Nominal display model in millimetres."""
PART = "electronic_ic_sensor_infrared_receiver_panhead_4_vishay_tsmp96000tt"
PACKAGE = "tsmp96000tt"
BOUNDS = [7.5, 5.3, 4]
PAGE = 4
MATERIALS = {
    "substrate": ("plastic", [.035, .033, .029], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("metal", [.72, .70, .66], .27),
    "lens": ("plastic", [.014,.006,.013], .13),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-1.905, -.635, .635, 1.905):
        yield "termination", box(x, -.105, 0, .50, 5.09, .17).val()
    base = box(0, 0, .17, 7.2, 5.3, 2.73).edges("|Z").fillet(.29)
    yield "substrate", base.val()
    shield = box(0, .17, 2.90, 7.5, 4.52, .095).edges("|Z").fillet(.21)
    bore = cq.Workplane("XY", origin=(0,.10,2.87)).circle(1.8).extrude(.3)
    yield "coating", shield.cut(bore).val()
    for s in (-1,1):
        yield "coating", box(3.675*s, .17, .15, .15, 3.98, 2.75).val()
    lens = cq.Workplane("XY", origin=(0, .10, 2.30)).sphere(1.7)
    yield "lens", lens.intersect(box(0,0,2.9,4,4,1.25)).val()
