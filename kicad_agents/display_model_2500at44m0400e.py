"""Johanson 2500AT44M0400 layout 1, feed on left."""
PART = "electronic_antenna_chip_8_mm_x_1_mm_2_4_ghz_johanson_technology_2500at44m0400e"
PACKAGE = "2500at44m0400e"
BOUNDS = [8, 1, 1]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.82, .79, .72], .34),
    "termination": ("metal", [.68, .67, .64], .29),
    "feed_band": ("plastic", [.24, .056, .019], .45),
}


def solids():
    import cadquery as cq

    def box(x, z, w, d, h):
        return cq.Workplane("XY", origin=(x, 0, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, .024, 7.94, .96, .952).edges().fillet(.034)
    for sign in (-1, 1):
        end = box(sign*3.75, 0, .50, 1, 1).edges().fillet(.036)
        body = body.cut(end)
        yield "termination", end.val()
    band = box(-2.99, .972, 1, .90, .009).edges("|Z").fillet(.012)
    yield "ceramic", body.cut(band).val()
    yield "feed_band", band.val()
