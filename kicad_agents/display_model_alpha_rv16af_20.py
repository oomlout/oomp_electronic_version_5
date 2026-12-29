"""Taiwan Alpha RV16AF-20, K20 shaft. Axis at Z12.5, PCB Z0, shaft toward -Y."""
PART = "electronic_potentiometer_rotary_16_mm_10000_ohm_linear_horizontal_taiwan_alpha_rv16af_20_20k_b10k_30h4"
PACKAGE = "alpha_rv16af_20"
PAGE = 2
BOUNDS = [17., 29.1, 24.5]
MATERIALS = {
    "ceramic": ("plastic", [.35, .105, .018], .55),
    "shield": ("metal", [.52, .51, .46], .38),
    "termination": ("metal", [.72, .71, .66], .24),
    "coating": ("metal", [.60, .57, .52], .31),
}


def solids():
    import cadquery as cq
    from math import pi, cos, sin, sqrt

    def plane(y):
        return cq.Workplane("XZ", origin=(0, y, 12.5))

    def disk(y, length, r):
        return plane(y).circle(r).extrude(length)

    def bar(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, c)

    # Drawn steel shell, phenolic wafer and stamped cover.
    yield "shield", disk(5.3, 5.95, 8.25).edges(">Y").fillet(.56).val()
    wafer = disk(-.65, 1.2, 7.95).union(bar(0, -1.25, 6.1, 14.6, 1.2, 6.2))
    yield "ceramic", wafer.val()
    # Preserve the four cardinal points in the tessellated cover.
    outline = plane(-1.85).moveTo(8.5, 0)
    for point in [(0, 8.5), (-8.5, 0), (0, -8.5), (8.5, 0)]:
        outline = outline.radiusArc(point, -8.5)
    cover = outline.close().extrude(1.95, clean=False)
    yield "coating", cover.val()
    for s in (-1, 1):
        for h in (-1, 1):
            tab = bar(0, -1.55, 20.64, 2., 4.65, .42)
            yield "shield", tab.rotate((0, 0, 12.5), (0, 1, 12.5),
                                      s * (55 if h > 0 else 125)).val()
    yield "shield", bar(-7.75, -4.8, 12.5, 1.2, 2., 2.8).val()
    for x in (-5, 0, 5):
        lug = bar(x, 0, -.25, 1., .5, 6.5).union(bar(x, 0, 4., 2.3, .5, 2.))
        rivet = cq.Workplane("XZ", origin=(x, .28, 5.1)).circle(.93).circle(.38).extrude(2.15)
        yield "termination", lug.union(rivet).val()

    # Washer, 10 mm AF nut and stylised M7 x 0.75 threaded collar.
    yield "coating", disk(-3.8, .4, 6.).val()
    yield "termination", plane(-4.2).polygon(6, 20/sqrt(3)).extrude(2.).edges("|Y").fillet(.16).val()
    yield "coating", disk(-6.2, 4.1, 3.19).val()
    for i in range(5):
        crest = disk(-6.38 - .75*i, .52, 3.5).edges().chamfer(.17)
        yield "termination", crest.val()
    yield "termination", disk(-10.3, 2.5, 2.65).val()
    points = [(r*cos(i*pi/18), r*sin(i*pi/18)) for i in range(36)
              for r in [3. if i % 2 == 0 else 2.63]]
    knob = plane(-12.8).polyline(points).close().extrude(11.)
    knob = knob.edges("<Y").chamfer(.23).cut(bar(0, -18.9, 12.5, 1., 10.2, 7.))
    for half in knob.solids().vals():
        yield "termination", half
