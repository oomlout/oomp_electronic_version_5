"""Toshiba UQFN10B, inset lead tips and bevel on terminal 1."""
PART = "electronic_ic_interface_usb_switch_uqfn_10_toshiba_tc7usb40mu_lf"
PACKAGE = "tc7usb40mu_lf"
BOUNDS = [1.4, 1.8, .48]
PAGE = 2
MARKING = dict(policy="verified_literal", text="A", physical_aspect=True,
               maximum_width_mm=.222, maximum_height_mm=.26, offset_x_mm=-.276, offset_y_mm=-.45)
INK = ("plastic", [.49, .47, .45], .47)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq
    body = cq.Workplane("XY", origin=(0, 0, .012)).box(1.4, 1.8, .468, centered=(True, True, False))
    body = body.edges("|Z").fillet(.02).edges(">Z").fillet(.015)
    lands = [(x, y, .475, .20) for x in (-.3875, .3875) for y in (.2, -.2)]
    lands += [(x, y, .20, .325) for x in (-.4, 0, .4) for y in (-.6625, .6625)]
    for i, (x, y, w, d) in enumerate(lands):
        if i == 0:
            outline = [(-.625,.1), (-.15,.1), (-.15,.2), (-.25,.3), (-.625,.3)]
            pad = cq.Workplane("XY").polyline(outline).close().extrude(.07)
        else:
            pad = cq.Workplane("XY", origin=(x, y, 0)).rect(w, d).extrude(.07)
        body = body.cut(pad)
        yield "termination", pad.val()
    dot = cq.Workplane("XY", origin=(-.38, .60, .47)).circle(.11).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
