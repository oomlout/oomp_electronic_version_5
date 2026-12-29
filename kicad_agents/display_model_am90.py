"""SHOU HAN AM90 male plug. Peg row at Y=0, board surface Z=0."""
PART = "electronic_connector_usb_a_through_hole_4_pin_right_angle_gold_shou_han_am90"
PACKAGE = "shou_han_am90"
BOUNDS = [12.52, 19.85, 5.85]
PAGE = 1
MATERIALS = {"termination": ("metal", [.71, .69, .67], .28),
             "ceramic": ("plastic", [.82, .80, .74], .31),
             "pin_indicator": ("metal", [.87, .57, .17], .25)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    shell = box(0, -8.375, .95, 12, 18.75, 4.5).edges("|Y").fillet(.39)
    inside = box(0, -8.375, .95, 11.40, 19.5, 3.90).edges("|Y").fillet(.16)
    shell = shell.cut(inside).cut(box(0, -.9, -.93, 13, 4.2, 1.86))
    for s in (-1, 1):
        window = box(s*3, -11.59, 1, 2.50, 2.0, 6).edges("|Z").fillet(.11)
        shell = shell.cut(window)
        for y in (-7.6, -3.6):
            yield "termination", box(s*5.98, y, .95, .15, .77, .77).edges("|X").fillet(.16).val()
        tab = box(s*5.85, 0, -.55, .30, 2, 2.9).edges("|X and <Z").fillet(.88)
        yield "termination", tab.val()
        yield "termination", box(s*6.03, 0, .33, .46, 2, .92).edges("|Y").fillet(.21).val()
        peg = cq.Workplane("XY", origin=(s*2.25, 0, -1.1)).circle(.425).extrude(1.12)
        yield "ceramic", peg.edges("<Z").fillet(.13).val()
    yield "termination", shell.val()
    yield "ceramic", box(0, -2.0, 1.45, 11.4, 6, 2.90).edges("|Y").fillet(.21).val()
    yield "ceramic", box(0, -11.24, -.16, 11.31, 12.5, 1.68).edges("|Z").fillet(.16).val()
    for x in (-3.5, -1., 1., 3.5):
        depth = 12 if abs(x) > 2 else 11
        yield "pin_indicator", box(x, -5-depth/2, .73, 1.03, depth, .12).edges("|Z").fillet(.13).val()
        path = [(1, .89), (2.10, .89), (2.10, -2.65), (1.90, -2.65),
                (1.90, .69), (1, .69)]
        bent = cq.Workplane("YZ", origin=(x-.30, 0, 0)).polyline(path).close().extrude(.60)
        yield "termination", bent.edges("|X").fillet(.075).val()
