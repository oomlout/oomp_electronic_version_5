"""GlobalTop GMS-3302 Titan X1, V0A figure 2.1. Patch faces up."""
PART = "electronic_module_gnss_globaltop_gms_3302"
PACKAGE = "globaltop_gms_3302"
PAGE = 10
BOUNDS = [12.5, 12.5, 6.8]
MARKING = dict(policy="illustrative_literal", text="TITAN X1", physical_aspect=True,
               maximum_width_mm=3.85, maximum_height_mm=.78,
               offset_x_mm=-2.30, offset_y_mm=3.42)
INK = ("plastic", [.035, .031, .031], .41)
MATERIALS = {
    "coating": ("plastic", [.84, .83, .81], .43),
    "ceramic": ("plastic", [.47, .32, .31], .40),
    "termination": ("metal", [.76, .60, .28], .30),
    "shield": ("metal", [.69, .68, .68], .30),
    "board": ("plastic", [.025, .075, .035], .42),
}


def solids():
    import cadquery as cq

    def plate(w, z, h):
        return cq.Workplane("XY", origin=(0, 0, z)).box(
            w, w, h, centered=(True, True, False)).edges("|Z").fillet(.07)

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    pcb = plate(12.5, 0, .60)
    for side in (-1, 1):
        row = side * 6.25
        for v in (-3., -1.8, -.6, .6, 1.8, 3.):
            drill = disc(row, v, -.05, .16, .70)
            copper = cq.Workplane("XY", origin=(side*5.93, v, .3)).box(.64, .49, .60)
            pcb = pcb.cut(copper)
            yield "termination", copper.cut(drill).val()
        for u in (-3.6, -2.4, -1.2, 1.2, 2.4, 3.6):
            drill = disc(u, row, -.05, .16, .70)
            copper = cq.Workplane("XY", origin=(u, side*5.93, .3)).box(.49, .64, .60)
            pcb = pcb.cut(copper)
            yield "termination", copper.cut(drill).val()
    contact = disc(-.7, 0, 0, .70, .03)
    yield "board", pcb.cut(contact).val()
    yield "shield", contact.val()
    yield "shield", plate(11., .6, 1.50).edges(">Z").fillet(.12).val()
    yield "board", plate(10.92, 2.10, .20).val()
    ceramic = cq.Workplane("XY", origin=(0, 0, 2.30)).polyline(
        [(-6,-6), (5,-6), (6,-5), (6,6), (-6,6)]).close().extrude(3.96)
    yield "ceramic", ceramic.edges("|Z").fillet(.10).edges(">Z").fillet(.05).val()
    yield "coating", plate(9.6, 6.26, .04).val()
    yield "shield", disc(-.7, 0, 6.30, .72, .50).edges(">Z").fillet(.39).val()
