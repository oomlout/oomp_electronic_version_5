"""Johanson 2450AT18B100, terminal diagram rotated for feed on left."""
PART = "electronic_antenna_chip_3_2_mm_x_1_6_mm_2_4_ghz_johanson_technology_2450at18b100e"
PACKAGE = "2450at18b100e"
BOUNDS = [3.2, 1.6, 1.3]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.84, .82, .77], .32),
    "termination": ("metal", [.65, .64, .62], .31),
    "feed_mark": ("plastic", [.21, .039, .015], .41),
}


def solids():
    import cadquery as cq

    def box(x, z, w, d, h):
        return cq.Workplane("XY", origin=(x, 0, z)).box(w, d, h, centered=(True, True, False))

    core = box(0, .024, 3.14, 1.55, 1.252).edges().fillet(.036)
    for sign in (-1, 1):
        end = box(sign*1.35, 0, .50, 1.6, 1.30).edges().fillet(.038)
        core = core.cut(end)
        yield "termination", end.val()
    mark = box(-.70, 1.272, .65, .58, .009).edges("|Z").fillet(.016)
    yield "ceramic", core.cut(mark).val()
    yield "feed_mark", mark.val()
