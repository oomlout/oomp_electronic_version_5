"""EVJ-Y81F30B14 at the CCW stop, mounting plane z=3.6 mm."""
PART = "electronic_potentiometer_rotary_12_mm_10000_ohm_linear_vertical_dual_panasonic_evj_y81f30b14"
PACKAGE = "evj_y81f30b14"
PAGE = 3
BOUNDS = [13.8, 17.95, 33.6]
MATERIALS = {
    "coating": ("plastic", [.015, .017, .021], .36),
    "housing": ("plastic", [.035, .031, .028], .46),
    "termination": ("metal", [.61, .59, .53], .34),
    "plate": ("metal", [.43, .42, .39], .39),
}


def solids():
    import cadquery as cq

    def slab(x, y, z, w, d, h, r=0):
        block = cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))
        return block.edges("|Z").fillet(r) if r else block

    def disc(z, radius, height):
        return cq.Workplane("XY", origin=(0, 0, z)).circle(radius).extrude(height)

    # Laminated potentiometer body and rear terminal carrier.
    yield "housing", slab(0, -.95, 4.25, 12.1, 15.5, 2.42, .36).val()
    yield "housing", slab(0, -.95, 6.75, 12.1, 15.5, 2.84, .36).val()
    yield "plate", slab(0, -.95, 6.67, 12.12, 15.49, .08, .25).val()
    yield "housing", slab(0, -9.01, 4.52, 13, 2.12, 4.96, .3).val()
    cover = slab(0, 0, 9.59, 12.1, 13, .36, .66)
    for s in (-1, 1):
        for t in (-1, 1):
            yield "housing", slab(5*s, 5*t, 3.6, 1.1, 1.3, .65, .12).val()
            stud = disc(9.95, .53, .28).edges(">Z").fillet(.14).translate((4.41*s, 5.51*t, 0))
            yield "coating", stud.val()
        yield "plate", slab(s*6.23, 0, 4.23, .38, 4.1, 5.61, .11).val()
        yield "plate", slab(s*6.32, 0, 3.6, 1.16, 2., .63, .13).val()
        clip = [(5.88, 3.6), (5.88, 1.7), (6.17, 1.2), (5.72, 0),
                (5.35, 0), (5.14, 1.2), (5.43, 1.7), (5.43, 3.6)]
        yield "plate", cq.Workplane("XZ", origin=(0, .95, 0)).polyline(
            [(s*x, z) for x, z in clip]).close().extrude(1.9).val()
    yield "plate", cover.val()
    yield "plate", disc(9.95, 3.65, .35).edges(">Z").fillet(.1).val()
    yield "coating", disc(10.3, 3.19, 1.05).val()
    shaft = disc(11.35, 3., 22.25).edges(">Z").chamfer(1.)
    cutter = slab(0, 4.5, 21.6, 9., 6., 13.).rotate((0, 0, 0), (0, 0, 1), -30)
    yield "coating", shaft.cut(cutter).val()
    for i, x in enumerate(range(-5, 6, 2)):
        z = 6.2 + 1.6 * (i % 2)
        leg = slab(x, -11., .4, .6, .30, z-.4)
        yield "termination", leg.union(slab(x, -10.56, z-.3, .6, 1.18, .3)).val()
