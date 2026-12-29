"""JUSHUO AFC07-S24ECA-00. Closed, top contact, p. 2. Pin 1 left."""
PART = "electronic_connector_fpc_0_5_mm_pitch_surface_mount_24_pin_right_angle_top_contact_stuffer_jushuo_afc07_s24eca_00"
PACKAGE = "afc07_s24eca_00"
BOUNDS = [17.60, 5.20, 2.00]
PAGE = 2
MATERIALS = {
    "ceramic": ("plastic", [.86, .81, .72], .39),
    "coating": ("plastic", [.018, .017, .021], .29),
    "termination": ("metal", [.72, .71, .68], .26),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    housing = box(0, .085, .10, 16.50, 3.33, 1.90).edges().fillet(.04)
    housing = housing.cut(box(0, -.33, .26, 12.60, 3.15, 1.30))
    yield "ceramic", housing.val()
    yield "coating", box(0, -2.09, .16, 17.60, 1.02, .55).edges().fillet(.045).val()
    yield "ceramic", box(0, -1.73, 1.32, 12.60, .42, .65).edges().fillet(.035).val()
    for s in (-1, 1):
        yield "coating", box(s*7.55, -2.09, .71, 2.50, 1.02, .93).edges().fillet(.06).val()
        yield "termination", box(s*7.35, -.17, 0, 1.8, 2.76, .10).val()
        yield "termination", box(s*8.32, -.17, .05, .14, 2.35, 1.39).val()
        yield "termination", box(s*8.32, -.17, 1.44, .36, 2.35, .12).val()
    for i in range(24):
        x = (i - 11.5)*.5
        yield "termination", box(x, 2.14, 0, .20, .92, .12).edges("|X").fillet(.03).val()
        yield "termination", box(x, 1.86, .12, .20, .23, 1.37).val()
        yield "termination", box(x, -.12, 1.11, .20, 2.83, .31).edges("|X").fillet(.07).val()
