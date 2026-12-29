"""SD-1462350001 p. 1. Illustrative LDS bands and wells, not an RF model."""
PART = "electronic_antenna_chip_3_mm_x_5_mm_1_575_ghz_molex_1462350001"
PACKAGE = "molex_1462350001"
PAGE = 1
BOUNDS = [3., 5., 4.]
MATERIALS = {"coating": ("plastic", [.047, .044, .045], .43),
             "termination": ("metal", [.82, .535, .154], .32)}


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, c, centered=(True, True, False))

    def rim(z, h, w):
        return box(0, 0, z, 3-2*w, 5-2*w, h).edges("|Z").fillet(.18-w)

    body = rim(.014, 3.986, .008)
    hub = cq.Workplane("XY", origin=(0, 0, 2.9)).circle(.77).extrude(1.2)
    for i in (-1, 1):
        for j in (-1, 1):
            well = box(i*.69, j*1.19, 3.07, 1.14, 2.14, 1.).edges("|Z").fillet(.098)
            body = body.cut(well.cut(hub))
            yield "termination", box(i*.95, j*1.95, 0, .7, .7, .017).val()
    body = body.cut(box(1.40, 0, 3.70, .33, 1.51, .4))
    yield "coating", body.val()
    for z in (.50, 1.91, 3.32):
        band = rim(z, .30, 0).cut(rim(z-.01, .32, .012))
        yield "termination", band.cut(box(1.49, 0, z-.01, .1, 3.9, .33)).val()
    for z in (.50, 1.91):
        ramp = (cq.Workplane("YZ", origin=(1.488, 0, 0)).moveTo(1.95, z)
                .lineTo(-1.95, z+1.41).lineTo(-1.95, z+1.71)
                .lineTo(1.95, z+.30).close().extrude(.012))
        yield "termination", ramp.val()
    yield "termination", box(1.494, -1.95, .014, .012, .31, .74).val()
    yield "termination", box(1.21, -1.95, .002, .58, .31, .018).val()
    yield "termination", cq.Workplane("XY", origin=(.88, 0, 0)).circle(.20).extrude(.016).val()
