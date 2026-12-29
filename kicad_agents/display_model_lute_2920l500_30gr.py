"""LUTE 2920L500/30GR. Mid-range envelope and illustrative laminate."""
PART = "electronic_fuse_2920_resettable_5_amp_30_volt_lute_2920l500_30gr"
PACKAGE = "lute_2920l500_30gr"
BOUNDS = [7.36, 5.12, 1.30]
PAGE = 2
MARKING = dict(policy="verified_literal", text="500", physical_aspect=True,
               maximum_width_mm=3.23, maximum_height_mm=1.21, offset_y_mm=-.87)
INK = ("plastic", [.87, .45, .26], .38)
MATERIALS = {
    "coating": ("plastic", [.024, .021, .024], .43),
    "termination": ("metal", [.70, .70, .68], .30),
    "laminate": ("plastic", [.19, .083, .057], .44),
}


def solids():
    import cadquery as cq

    def box(x, z, w, h):
        return cq.Workplane("XY", origin=(x, 0, z)).box(w, 5.12, h, centered=(True, True, False))

    def bore(x, r):
        return cq.Workplane("XY", origin=(x, 0, -.01)).circle(r).extrude(1.32)

    stack = box(0, .03, 7.36, 1.24).edges("|Z").fillet(.05)
    for side in (-1, 1):
        x = 3.68 * side
        stack = stack.cut(bore(x, .33))
        cap = box(3.18 * side, 0, 1., .03).cut(bore(x, .30))
        yield "termination", cap.val()
        yield "termination", cap.translate((0, 0, 1.27)).val()
        rim = bore(x, .33).intersect(box(0, .03, 7.36, 1.24)).cut(bore(x, .30))
        yield "termination", rim.val()
    for z in (.25, .50, .75, 1.):
        for side in (-1, 1):
            strip = cq.Workplane("XY", origin=(0, 2.545 * side, z)).box(7.08, .03, .045)
            stack = stack.cut(strip)
            yield "laminate", strip.val()
    yield "coating", stack.val()
