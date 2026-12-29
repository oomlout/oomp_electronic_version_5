"""Molex SD-104224-001 sheet 1. Empty socket, entry from -Y."""
PART = "electronic_connector_nano_sim_surface_mount_6_pin_molex_104224_0820"
PACKAGE = "molex_104224_0820"
PAGE = 1
BOUNDS = [10.35, 12.55, 1.11]
MARKING = dict(policy="verified_literal", text="molex", maximum_width_mm=2.74,
               maximum_height_mm=.62, offset_x_mm=2.83, offset_y_mm=3.05)
MATERIALS = {"coating": ("metal", [.47, .46, .44], .31),
             "termination": ("metal", [.68, .67, .65], .26),
             "ceramic": ("plastic", [.8, .74, .61], .32),
             "pin_indicator": ("metal", [.94, .56, .14], .24)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    cover = box(0, -.125, 1.06, 9.75, 12.30, .10)
    cover = cover.cut(box(0, -5.75, 1, 7.95, 3.78, .5).edges("|Z").fillet(1.60))
    cover = cover.cut(box(0, 5.95, 1, 7.05, 3.87, .5).edges("|Z").fillet(.92))
    cover = cover.cut(box(-3.53, -2.26, 1, 1.03, 1.54, .4).edges("|Z").fillet(.16))
    for s in (-1, 1):
        fork = [(s*x, y) for x, y in [(.47, -2.72), (.47, .24), (1.29, .24),
                (2.32, -2.72), (2.06, -2.72), (1.12, -.05), (.71, -.05), (.71, -2.72)]]
        cut = cq.Workplane("XY", origin=(0, 0, .9)).polyline(fork).close().extrude(.35)
        cover = cover.cut(cut.edges("|Z").fillet(.10))
        yield "termination", box(4.825*s, -.125, .545, .1, 12.30, .93).val()
        yield "ceramic", box(4.60*s, -.15, .518, .34, 12.12, .96).val()
        for y in (-4.775, 2.425):
            lug = box(s*4.95, y, .063, .45, 1.80, .126).edges("|Z").fillet(.11)
            yield "termination", lug.val()
        for y in (-1.925, -.725, .475):
            yield "pin_indicator", box(s*4.69, y, .05, .82, .4, .1).val()
        yield "termination", box(s*1.82, 5.97, .05, .60, .61, .10).val()
    yield "coating", cover.edges(">Z").fillet(.024).val()
    yield "ceramic", box(0, 5.67, .55, 8.92, .66, .90).val()
    yield "ceramic", box(0, -.23, .084, 8.96, 11.91, .132).val()
    for x in (-2.54, 0, 2.54):
        for y, s in [(-5.91, 1), (4.84, -1)]:
            spring = [(y + s*u, z) for u, z in [(0, .15), (.55, .33), (.85, .33),
                      (2.83, .16), (2.83, .11), (.85, .27), (.55, .27), (.18, .15)]]
            post = cq.Workplane("YZ", origin=(x-.31, 0, 0)).polyline(spring).close().extrude(.62)
            yield "pin_indicator", post.val()
