"""HUAWHA MLT-7525 p. 4. Recessed polarity and sound direction symbols."""
PART = "electronic_buzzer_magnetic_passive_surface_mount_7_5_mm_2700_hz_jiangsu_huawha_mlt_7525"
PACKAGE = "mlt_7525"
BOUNDS = [7.5, 7.5, 2.5]
PAGE = 4
MATERIALS = {
    "coating": ("plastic", [.052, .054, .066], .48),
    "ceramic": ("plastic", [.008, .009, .013], .46),
    "termination": ("metal", [.66, .66, .65], .27),
}


def solids():
    import cadquery as cq

    def slab(x, y, z, w, h, t):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, h, t, centered=(True, True, False))

    # Top view with port on the left, pin 1 at lower right.
    for x in (-3.10, 3.10):
        for y in (-3.10, 3.10):
            yield "termination", slab(x, y, 0, 1.30, 1.30, .15).val()
    shell = slab(0, 0, .15, 7.5, 7.5, 2.35).edges("|Z").chamfer(1.12)
    shell = shell.edges(">Z").fillet(.055).cut(slab(-3.50, 0, .85, 1.4, 2.4, .92))
    yield "ceramic", slab(-2.84, 0, .86, .08, 2.38, .90).val()
    ring = cq.Workplane("XY", origin=(2.1, -2.1, 2.43)).circle(.82).circle(.70).extrude(.15)
    shell = shell.cut(ring)
    for w, h in [(.14, 1.26), (1.26, .14)]:
        shell = shell.cut(slab(2.1, -2.1, 2.43, w, h, .15))
    arrow = cq.Workplane("XY", origin=(-2.14, 0, 2.43))
    arrow = arrow.polyline([(-.52, 0), (.45, .58), (.45, -.58)]).close().extrude(.15)
    centre = cq.Workplane("XY", origin=(-2.14, 0, 2.41))
    centre = centre.polyline([(-.30, 0), (.33, .38), (.33, -.38)]).close().extrude(.20)
    yield "coating", shell.cut(arrow.cut(centre)).val()
