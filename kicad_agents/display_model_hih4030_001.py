"""Honeywell HIH-4030 Fig. 5. Tape removed, support at top."""
PART = "electronic_ic_sensor_humidity_smd_3_honeywell_hih_4030_001"
PACKAGE = "hih4030_001"
PAGE = 5
BOUNDS = [4.17, 12.91, 2.95]
MATERIALS = {
    "coating": ("plastic", [.013, .011, .012], .46),
    "lid": ("plastic", [.021, .021, .023], .41),
    "sensor": ("metal", [.072, .064, .052], .38),
    "termination": ("metal", [.72, .71, .69], .32),
}


def solids():
    import cadquery as cq

    def slab(z, height):
        return cq.Workplane("XY", origin=(0, .38, z)).box(
            4.17, 8.59, height, centered=(True, True, False)).edges("|Z").fillet(.07)

    base = slab(.33, 2.02)
    lid = slab(2.35, .60).edges(">Z").fillet(.028)

    def disc(y, z, radius, height):
        return cq.Workplane("XY", origin=(0, y, z)).circle(radius).extrude(height)

    # Opening location from 5.7 mm dimension in Fig. 5, not the conflicting
    # 0.57 label on the installation sheet. Recess sizes are illustrative.
    port = -3.915 + 5.7
    lid = lid.cut(disc(port, 2.82, 1.52, .2)).cut(disc(port, 2.33, .77, .52))
    lid = lid.cut(disc(-1.55, 2.89, .77, .12)).cut(disc(-1.55, 2.62, .55, .30))
    yield "lid", lid.val()
    yield "coating", base.cut(disc(port, 1.6, .77, .8)).val()
    yield "sensor", disc(port, 1.60, .76, .03).val()

    def lead(x, start, sign, w, run, reach):
        path = [(0, .92), (run-.50, .92), (run, .18), (reach, .18),
                (reach, 0), (run-.10, 0), (run-.60, .74), (0, .74)]
        return cq.Workplane("YZ", origin=(x-w/2, 0, 0)).polyline(
            [(start + sign*dy, z) for dy, z in path]).close().extrude(w).val()

    for x in (-1.27, 0, 1.27):
        yield "termination", lead(x, -3.915, -1, .38, 1.32, 2.54)
    yield "termination", lead(0, 4.675, 1, 1.15, .94, 1.07)
    tab = cq.Workplane("XY", origin=(0, 6.10, .09)).box(2.27, .71, .18)
    yield "termination", tab.edges("|Z").fillet(.04).val()
