"""Macronix Fig. 20-4 USON. Top view with CS or E0 lower left."""
PART = "electronic_ic_memory_serial_flash_8_megabit_uson_8_macronix_mx25r8035fzuil0"
PACKAGE = "uson_8"
BOUNDS = [2, 3, .55]
PAGE = 89
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": ("plastic", [.45, .43, .39], .47),
}


def solids():
    import cadquery as cq

    z = .035
    body = (cq.Workplane("XY", origin=(0, 0, z))
            .box(2, 3, .55-z, centered=(True, True, False))
            .edges("|Z").fillet(.03).edges(">Z").fillet(.02))
    for x in (-.75, -.25, .25, .75):
        for y in (-1.25, 1.25):
            land = cq.Workplane("XY", origin=(x, y, 0)).box(
                .25, .4, z, centered=(True, True, False))
            yield "termination", land.edges("|Z").fillet(.012).val()
    pad = cq.Workplane("XY").polyline([(-.8, -.03), (-.73, -.1), (.8, -.1),
                                       (.8, .1), (-.8, .1)]).close()
    yield "termination", pad.extrude(z).val()
    dot = cq.Workplane("XY", origin=(-.69, -1.12, .54)).circle(.098).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
