"""MEIHUA MHPA2121URGBDT Rev. 2 p. 2. Unlit display model in mm."""
PART = "electronic_led_2121_rgb_common_anode_meihua_mhpa2121urgbdt"
PACKAGE = "mhpa2121urgbdt"
BOUNDS = [2.1, 2.1, 1.0]
PAGE = 2
MATERIALS = {
    "ceramic": ("plastic", [.016, .015, .022], .26),
    "pin_indicator": ("metal", [.63, .43, .17], .24),
    "coating": ("lens", [.31, .29, .33], .32),
    "termination": ("metal", [.65, .68, .69], .26),
}


def solids():
    import cadquery as cq
    # Top left is the common anode in the component-side view. The optical
    # aperture, surface recesses and metal thickness are approximate.
    base = (cq.Workplane("XY", origin=(0, 0, .069)).box(2.04, 2.1, .441, centered=(True, True, False))
            .edges("|Z").fillet(.064))
    yield "ceramic", base.val()
    frame = (cq.Workplane("XY", origin=(0, 0, .51)).rect(2.1, 2.1)
             .workplane(offset=.49).rect(1.99, 1.99).loft()
             .edges(">Z").fillet(.034).faces(">Z").workplane().circle(.785).cutBlind(-.375))
    index = (cq.Workplane("XY", origin=(0, 0, .50))
             .polyline([(-1.1, 1.1), (-1.1, .52), (-.52, 1.1)]).close().extrude(.55))
    yield "ceramic", frame.cut(index).val()
    # Illustrative die outlines behind the dark diffuser, no printed RGB text.
    for x in (-.31, 0, .31):
        yield "pin_indicator", cq.Workplane("XY", origin=(x, 0, .625)).rect(.15, .19).extrude(.03).val()
    yield "coating", cq.Workplane("XY", origin=(0, 0, .656)).circle(.784).extrude(.337).edges(">Z").fillet(.018).val()
    for x in (-.8, .8):
        for y in (-.5, .5):
            foot = cq.Workplane("XY").box(.5, .5, .07).translate((x, y, .035))
            wrap = cq.Workplane("XY").box(.032, .5, .435).translate((1.034 if x > 0 else -1.034, y, .2825))
            yield "termination", foot.union(wrap).edges("|Y").fillet(.012).val()
