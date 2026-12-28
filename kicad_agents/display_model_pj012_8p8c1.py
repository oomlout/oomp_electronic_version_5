"""On Shore PJ012-8P8C1, open face +Z, latch toward +Y, p. 1."""
PART = "electronic_connector_rj45_8p8c_through_hole_vertical_on_shore_technology_pj012_8p8c1"
PACKAGE = "pj012_8p8c1"
BOUNDS = [15.50, 16.50, 20.28]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.011, .012, .014], .35),
    "termination": ("metal", [.68, .53, .28], .34),
    "pin_indicator": ("metal", [.81, .52, .16], .20),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    shell = box(0, -1.75, 0, 15.50, 16.50, 16.38).edges("|Z").fillet(.12)
    shell = shell.cut(box(0, -2.18, 2.51, 12.08, 8.82, 14.1))
    shell = shell.cut(box(0, 2.86, 2.51, 6.6, 1.82, 14.1))
    shell = shell.cut(box(0, 4.46, 2.51, 4.34, 3.13, 14.1))
    for i in range(8):
        x = (3.5 - i)*1.016
        shell = shell.cut(box(x, -7.35, 2., .66, 3.63, 14.55))
        lead = cq.Workplane("XY").center((3.5-i)*1.27, -8.89 if i%2 else -6.35)
        yield "termination", lead.circle(.225).extrude(-3.25).edges("<Z").fillet(.045).val()
        wire = cq.Solid.makeCylinder(.225, 11.8, (x, -3.27, 3.45), (0, -3.55, 11.25))
        crown = cq.Workplane("YZ", origin=(x, -7.55, 14.52)).circle(.75).circle(.30).extrude(.225, both=True)
        crown = crown.intersect(box(x, -7.55, 14.51, 1., 2., .91))
        yield "pin_indicator", crown.union(wire).val()
    yield "ceramic", shell.val()
    for sign in (-1, 1):
        x = sign*5.715
        post = cq.Workplane("XY").center(x, 0)
        peg = post.circle(1.55).extrude(-1.65).union(post.circle(1.31).extrude(-3.90))
        barb = cq.Solid.makeCone(1.30, 1.70, 1.24, (x, 0, -3.90))
        peg = peg.union(barb).cut(box(x, 0, -3.93, 4., .68, 3.32))
        yield "ceramic", peg.val()
