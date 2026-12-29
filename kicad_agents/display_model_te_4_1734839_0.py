"""Closed 40-way stuffer. TE product dimensions with the KiCad fabrication outline."""
PART = "electronic_connector_fpc_0_5_mm_pitch_surface_mount_40_pin_right_angle_top_contact_stuffer_te_connectivity_4_1734839_0"
PACKAGE = "te_4_1734839_0"
BOUNDS = [25.43, 5.1, 2.05]
PAGE = 1
MATERIALS = {
    "resin": ("plastic", [.54, .46, .32], .43),
    "stuffer": ("plastic", [.76, .71, .61], .39),
    "termination": ("metal", [.92, .63, .24], .29),
    "anchor": ("metal", [.62, .6, .57], .30),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Rear termination row at +Y, entry at -Y. The slot accepts a 0.30 mm flex.
    body = box(0, .45, .15, 24.12, 2.8, 1.90).edges().fillet(.055)
    body = body.cut(box(0, -.56, .6, 20.7, 2.86, 1.21))
    yield "resin", body.val()
    yield "stuffer", box(0, -1.75, .19, 25.43, 1.60, .53).edges().fillet(.05).val()
    yield "stuffer", box(0, -1.75, 1.19, 25.43, 1.60, .77).edges().fillet(.065).val()
    for side in (-1, 1):
        yield "stuffer", box(side*11.57, -1.76, .72, 2.04, 1.57, .47).val()
        yield "anchor", box(side*11.42, .61, 0, 1.05, 2.55, .15).val()
        yield "anchor", box(side*12.125, .52, .08, .13, 2.28, 1.02).val()
        yield "anchor", box(side*11.95, .52, .06, .4, 2.28, .09).val()
    for i in range(40):
        x = (i - 19.5)*.5
        yield "termination", box(x, 2, 0, .18, 1.1, .15).edges("|X").fillet(.028).val()
        yield "termination", box(x, 1.92, .15, .18, .25, 1.2).val()
        yield "termination", box(x, -.11, 1.095, .19, 2.04, .26).edges("|X").fillet(.06).val()
