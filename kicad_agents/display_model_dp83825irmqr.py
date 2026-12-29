"""DP83825I RMQ0024A, TI 4221088/B. Pin one upper left."""
PART = "electronic_ic_interface_ethernet_phy_10_100_wqfn_24_texas_instruments_dp83825irmqr"
PACKAGE = "rmq0024a"
BOUNDS = [3., 3., .80]
PAGE = 92
MARKING = dict(policy="verified_literal", text="825I", physical_aspect=True,
               maximum_width_mm=1.19, maximum_height_mm=.36,
               offset_x_mm=-.31, offset_y_mm=.86)
INK = ("plastic", [.33, .32, .29], .48)
MATERIALS = {
    "coating": ("plastic", [.017, .016, .020], .46),
    "termination": ("metal", [.74, .61, .40], .32),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, .025, 3, 3, .775).edges("|Z").fillet(.04).edges(">Z").fillet(.032)
    for sign in (-1, 1):
        v = sign * 1.375
        for u in (-.9, -.5, 0., .5, .9):
            width = .20 if u else .40
            for x, y, w, d in ((v, u, .25, width), (u, v, width, .25)):
                pad = box(x, y, 0, w, d, .125).edges("|Z").fillet(.015)
                body = body.cut(pad)
                yield "termination", pad.val()
        for col in (-1, 1):
            corner = box(col*1.325, sign*1.325, 0, .25, .25, .025)
            yield "termination", corner.edges("|Z").fillet(.038).val()
    yield "termination", box(0, 0, 0, 1.9, 1.9, .025).edges("|Z and <X and >Y").chamfer(.245).val()
    dot = cq.Workplane("XY", origin=(-1.15, 1.1, .79)).circle(.10).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
