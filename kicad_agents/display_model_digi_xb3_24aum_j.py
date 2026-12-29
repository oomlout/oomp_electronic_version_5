"""Digi XBee 3 Micro. Inches converted per 90001543, pp. 34–35 and 98."""
PART = "electronic_module_zigbee_xbee_3_micro_digi_international_xb3_24aum_j"
PACKAGE = "digi_xb3_24aum_j"
PAGE = 34
BOUNDS = [13.5636, 19.304, 2.413]
MARKING = dict(policy="verified_literal", text="XB3-24AUM-J", rotation_degrees=270,
               physical_aspect=True, maximum_width_mm=5.9, maximum_height_mm=.72,
               offset_x_mm=-.25, offset_y_mm=.25)
INK = ("plastic", [.021, .021, .024], .43)
MATERIALS = {
    "coating": ("plastic", [.89, .88, .84], .48),
    "board": ("plastic", [.015, .020, .027], .4),
    "termination": ("metal", [.91, .64, .22], .28),
    "shield": ("metal", [.65, .62, .56], .3),
    "insulator": ("plastic", [.75, .73, .64], .43),
}

def module(chip):
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    board = box(0, 0, 0, 13.5636, 19.304, .7874)
    for side, count in [(-1, 12), (1, 14), (0, 8)]:
        for i in range(count):
            if side:
                x, y = side*6.7818, -7.8994 + i*1.24968
                pad = box(x-side*.36, y, 0, .72, .76, .7874)
            else:
                x, y = -4.3815 + i*1.24968, -9.652
                pad = box(x, y+.36, 0, .76, .72, .7874)
            hole = cq.Workplane("XY", origin=(x, y, -.01)).circle(.275).extrude(.82)
            board = board.cut(pad)
            yield "termination", pad.cut(hole).val()
    index = cq.Workplane("XY", origin=(-5.42, 8.45, 0)).circle(.50).extrude(.79)
    yield "board", board.cut(index).val()
    yield "termination", index.cut(cq.Workplane("XY", origin=(-5.42, 8.45, 0)).circle(.33).extrude(.8)).val()
    can = box(0, -1.6129, .7874, 11.8364, 14.3002, 1.3624)
    yield "shield", can.edges("|Z").fillet(.34).edges(">Z").fillet(.16).val()
    yield "coating", box(0, -1.6129, 2.1498, 10.9, 13.48, .06).edges("|Z").fillet(.70).val()
    if chip:
        yield "insulator", box(.165, 8.9916, .7874, 1.2, .8128, .75).edges("|Z").fillet(.06).val()
        for x in (-.535, .865):
            yield "shield", box(x, 8.9916, .7874, .20, .8128, .75).val()
    else:
        x, y = -1.9558, 7.8232
        yield "insulator", box(x, y, .7874, 2.55, 2.55, .53).edges("|Z").fillet(.16).val()
        ring = cq.Workplane("XY", origin=(x, y, 1.3174)).circle(1.0).circle(.79).extrude(1.0956)
        yield "shield", ring.edges(">Z").fillet(.055).val()
        yield "termination", cq.Workplane("XY", origin=(x, y, 1.3174)).circle(.16).extrude(.89).val()
        for dx in (-1.45, 1.45):
            yield "shield", box(x+dx, y, .7874, .35, 1.9, .27).val()


def solids():
    yield from module(False)
