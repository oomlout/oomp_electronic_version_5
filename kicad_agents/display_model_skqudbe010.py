"""ALPS SKQUDBE010. Offset centre contacts face toward common and C."""
PART = "electronic_switch_tactile_surface_mount_5_way_alps_alpine_skqudbe010"
PACKAGE = "skqudbe010"
PAGE = 1
BOUNDS = [10.7, 10., 8.6]
MATERIALS = {"case": ("plastic", [.013, .012, .014], .49),
             "stem": ("plastic", [.033, .031, .032], .41),
             "cap": ("metal", [.54, .54, .53], .33),
             "termination": ("metal", [.68, .65, .62], .32)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def circle(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    yield "case", box(0, 0, .06, 10, 10, 2.80).edges("|Z").fillet(.39).val()
    plate = box(0, 0, 2.86, 9.84, 9.84, .29).edges("|Z").fillet(.78)
    yield "cap", plate.cut(circle(0, 0, 2.8, 3.24, 1)).edges().fillet(.058).val()
    for side in (-1, 1):
        for y in (-3.25, -.45, 3.25):
            foot = box(5.12*side, y, 0, .46, .7 if y == -.45 else .9, .66)
            yield "termination", foot.edges("|Y").fillet(.091).val()
        for y in (-3.83, 3.83):
            yield "case", circle(3.83*side, y, 3.15, .74, .37).edges(">Z").fillet(.155).val()
    yield "stem", circle(0, 0, 2.86, 2.975, 2.94).edges(">Z").fillet(.10).val()
    knob = box(0, 0, 5.80, 3.20, 3.20, 2.8).edges().fillet(.095)
    for side in (-1, 1):
        knob = knob.cut(box(side*1.59, 0, 6.15, .34, 2.34, 2.05))
    yield "stem", knob.cut(circle(0, 0, 8.22, .49, .6)).val()
