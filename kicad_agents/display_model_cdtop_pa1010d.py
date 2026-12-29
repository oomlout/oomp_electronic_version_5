"""CDTop PA1010D. Antenna up, pin 1 at upper left, dimensions from V.03."""
PART = "electronic_module_gnss_cdtop_pa1010d"
PACKAGE = "cdtop_pa1010d"
BOUNDS = [10., 10., 6.8]
PAGE = 10
MARKING = dict(policy="verified_literal", text="PA1010D", physical_aspect=True,
               maximum_width_mm=4.05, maximum_height_mm=.78, offset_y_mm=-2.25)
INK = ("plastic", [.022, .021, .019], .44)
MATERIALS = {
    "coating": ("plastic", [.89, .87, .84], .43),
    "ceramic": ("plastic", [.68, .40, .09], .4),
    "termination": ("metal", [.83, .55, .16], .32),
    "shield": ("metal", [.69, .70, .71], .31),
    "board": ("plastic", [.014, .08, .032], .43),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def plate(size, z, h, edge):
        return cq.Workplane("XY", origin=(0, 0, z)).box(
            size, size, h, centered=(True, True, False)).edges("|Z").fillet(edge)

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    pcb = plate(10., .3, .6, .08)
    for x in (-5., 5.):
        for y in (3.85, 2.25, -.65, -2.25, -3.85):
            drill = disc(x, y, .28, .30, .64)
            plating = cq.Workplane("XY", origin=(.955*x, y, .60)).box(.45, .8, .60)
            pcb = pcb.cut(plating)
            yield "termination", plating.cut(drill).val()
    yield "board", pcb.val()
    yield "shield", disc(0, .5, 0, .60, .30).val()
    yield "shield", plate(9.82, .9, 1.4, .18).edges(">Z").fillet(.06).val()
    yield "board", plate(9.34, 2.3, .20, .15).val()
    yield "ceramic", plate(10., 2.5, 3.94, .26).edges(">Z").fillet(.06).val()
    feed = disc(0, .5, 6.44, 1.30, .08)
    yield "coating", plate(9.84, 6.44, .06, .28).cut(feed).val()
    yield "termination", feed.val()
    yield "shield", disc(0, .5, 6.52, 1., .28).edges(">Z").fillet(.20).val()
    yield "pin_indicator", disc(-3.75, 3.32, 6.50, .61, .008).val()
