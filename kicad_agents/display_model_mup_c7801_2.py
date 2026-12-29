"""MUP-C7801-2 §4, empty socket without posts. Entry faces -Y."""
PART = "electronic_connector_nano_sim_surface_mount_6_pin_push_push_card_detect_mup_mup_c7801_2"
PACKAGE = "mup_c7801_2"
BOUNDS = [13.0, 14.45, 1.35]
PAGE = 8
MATERIALS = {"coating": ("metal", [.54, .51, .48], .35),
             "ceramic": ("plastic", [.012, .014, .021], .44),
             "termination": ("metal", [.71, .50, .22], .31)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def window(x, y, w, d):
        return box(x, y, 1.12, w, d, .4).edges("|Z").fillet(min(.11, w/3))

    lid = box(0, 0, 1.24, 12.20, 13.50, .11).edges("|Z").fillet(.11)
    base = box(0, 0, .03, 11.98, 13.50, .24)
    for x in (-3.82, -1.28, 1.26):
        for y in (-5.15, 1.70):
            base = base.cut(box(x, y, 0, 1.28, 2.58, .50))
            if y < 0 or x < 0:
                lid = lid.cut(cq.Workplane("XY", origin=(x, y, 1.1)).circle(.48).extrude(.4))
            bend = [(-1.37, .10), (-1.37, .21), (.53, .60), (.83, .55),
                    (1.02, .35), (.90, .34), (.69, .46), (.53, .49)]
            yield "termination", (cq.Workplane("YZ", origin=(x-.30, y, 0))
                                  .polyline(bend).close().extrude(.60).val())
    yield "ceramic", base.val()
    yield "ceramic", box(0, 6.06, .27, 11.98, 1.38, .97).val()
    yield "ceramic", box(-5.75, -.69, .27, .48, 12.12, .97).val()
    yield "ceramic", box(4.75, -.69, .27, 2.48, 12.12, .97).val()
    for x in (-4.82, -3.55, -2.28, -1.01, .26, 1.53, 2.48):
        tail = box(x, 7.13, 0, .30, 1.14, .13).union(box(x, 6.83, .12, .30, .22, .35))
        yield "termination", tail.edges("|X").fillet(.03).val()
    for s in (-1, 1):
        wall = box(6.045*s, 0, .13, .11, 13.34, 1.11)
        for y in (-4.1, 4.1):
            wall = wall.cut(box(s*6, y, .35, .45, 1.75, .48))
        yield "coating", wall.val()
        for y in (-6., 6.):
            yield "termination", box(6.245*s, y, 0, .51, 1.41, .13).edges("|Z").fillet(.08).val()
        cut = window(1.21+s*.91, 3.72, .24, 3.28)
        lid = lid.cut(cut.rotate((1.21+s*.91, 3.72, 0), (1.21+s*.91, 3.72, 1), -s*14))
        lid = lid.cut(window(4.47+s*.77, -3.73, .24, 4.08))
    for opening in [(4.45, 2.59, .64, 3.32), (1.21, 5.16, 1.61, 1.01),
                    (1.21, 2.52, .62, 1.61), (4.47, -2.60, 1.52, 1.94)]:
        lid = lid.cut(window(*opening))
    yield "coating", lid.val()
