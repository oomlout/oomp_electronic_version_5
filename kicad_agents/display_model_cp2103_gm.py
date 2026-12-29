"""Silicon Labs CP2103 Rev. 1.0, Fig. 3 option 1, both SGND contacts."""
PART = "electronic_ic_interface_usb_to_uart_qfn_28_silicon_labs_cp2103_gm"
PACKAGE = "cp2103_gm_qfn28"
PAGE = 10
BOUNDS = [5., 5., .9]
MARKING = dict(policy="verified_literal", text="SILABS\nCP2103", physical_aspect=True,
               maximum_width_mm=3.05, maximum_height_mm=1.50, offset_y_mm=.93)
INK = ("plastic", [.49, .47, .44], .47)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, w, d):
        return cq.Workplane("XY", origin=(x, y, 0)).box(w, d, .25, centered=(True, True, False))

    body = cq.Workplane("XY", origin=(0, 0, .07)).rect(5, 5).extrude(.83)
    body = body.edges("|Z").fillet(.04).edges(">Z").fillet(.036)
    lands = [box(0, 0, 3.15, 3.15).val(), box(-2.1025, 2.1025, .435, .435).val()]
    for i in range(-3, 4):
        land = box(-2.225, i*.5, .55, .25).edges("|Z and >X").fillet(.12).val()
        for angle in (0, 90, 180, 270):
            lands.append(land.rotate((0, 0, 0), (0, 0, 1), angle))
    dot = cq.Workplane("XY", origin=(-1.92, 1.4, .89)).circle(.156).extrude(.01)
    yield "coating", body.cut(cq.Compound.makeCompound(lands)).cut(dot).val()
    yield "pin_indicator", dot.val()
    for land in lands:
        yield "termination", land
