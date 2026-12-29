"""Molex SD-104031-001. Top view, empty, card enters from -Y."""
PART = "electronic_connector_micro_sd_surface_mount_8_pin_push_pull_card_detect_molex_104031_0811"
PACKAGE = "molex_104031_0811"
BOUNDS = [11.95, 11.4, 1.42]
PAGE = 1
MARKING = dict(policy="illustrative_literal", text="molex", physical_aspect=True,
               maximum_width_mm=2.82, maximum_height_mm=.73, offset_x_mm=-3.60, offset_y_mm=4.69)
INK = ("plastic", [.065, .064, .065], .48)
MATERIALS = {
    "coating": ("metal", [.56, .56, .55], .32),
    "ceramic": ("plastic", [.012, .013, .019], .41),
    "termination": ("metal", [.66, .66, .63], .28),
    "pin_indicator": ("metal", [.85, .56, .17], .26),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def slot(x, y, w, d, r):
        return box(x, y, 1.2, w, d, .4).edges("|Z").fillet(r)

    lid = box(0, 0, 1.31, 11.95, 11.4, .11)
    lid = lid.cut(slot(-.745, -5.65, 8.66, 2.70, .34))
    lid = lid.cut(slot(4.23, 3.94, 2.02, 2.20, .48))
    lid = lid.cut(slot(4.89, .82, .73, .84, .29))
    lid = lid.cut(slot(5.23, -2.55, .58, .99, .18))
    for x in (-4.52, -3.12, 1.55, 2.92):
        lid = lid.cut(slot(x, 5.64, .22, .55, .1))
    base = box(0, .42, .045, 11.69, 9.43, .175)
    base = base.cut(box(-.745, .24, -.05, 8.82, 4.82, .55))
    for n in range(8):
        x = 3.105 - n*1.1
        lid = lid.cut(slot(x, 1.98 + (.09 if n in (1, 2, 6) else 0), .79, .84, .18))
        for y in (-3.69, -2.95):
            base = base.cut(cq.Workplane("XY", origin=(x, y, 0)).circle(.17).extrude(.4))
        yield "termination", box(x, -5, 0, .34, 1.30, .11).val()
        profile = [(-4.35, 0), (-4.35, .11), (-4.16, .20), (-2.18, .20),
                   (1.67, .74), (2.25, .49), (2.25, .39), (1.67, .64),
                   (-2.18, .10), (-4.16, .10)]
        finger = cq.Workplane("YZ", origin=(x-.17, 0, 0)).polyline(profile).close().extrude(.34)
        yield "pin_indicator", finger.edges("|X").fillet(.026).val()
    yield "coating", lid.edges(">Z").fillet(.024).val()
    yield "ceramic", base.val()
    yield "ceramic", box(0, 5.38, .22, 11.66, .48, 1.09).val()
    for sign in (-1, 1):
        wall = box(sign*5.92, 0, .14, .11, 11.4, 1.17)
        for y in (-3.87, -1.23, 2.21):
            wall = wall.cut(box(sign*5.92, y, .42, .4, 1.21, .53))
        yield "termination", wall.val()
        yield "ceramic", box(sign*5.73, .37, .22, .24, 9.54, 1.09).val()
    for x, y, w, d in [(-3.73, 5.38, 1.35, .64), (2.24, 5.38, 1.35, .64),
                       (-5.59, -5.10, .77, 1.20), (5.44, -5.26, 1.07, .88)]:
        yield "termination", box(x, y, 0, w, d, .14).val()
    for y, end in ((.7, 4.64), (4.4, 4.07)):
        yield "termination", box(5.70, y, 0, .55, .46, .139).val()
        arm = cq.Workplane("XY", origin=(0, 0, .27)).polyline([
            (5.51, y), (5.51, y+.12), (end, 4.98), (end-.07, 4.88)]).close()
        yield "pin_indicator", arm.extrude(.48).val()
