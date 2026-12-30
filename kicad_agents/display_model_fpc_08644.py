"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_connector_fpc_0_5_mm_pitch_surface_mount_4_pin_right_angle_top_contact_slide_lock_4ucon_08644"
PACKAGE = "fpc_08644"
BOUNDS = [7.5, 5.15, 2.04]
PAGE = 1
MATERIALS = {
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'ceramic': ('plastic', [0.86, 0.833, 0.749], 0.4),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    # Closed position with slot on the -Y edge.
    base = box(0,  .175, .04, 6.2, 3.2, 2.)
    base = base.cut(box(0, -.51, .48, 2.62, 3.49, 1.19))
    yield "ceramic", base.edges("|Z").fillet(.05).val()
    for side in (-1, 1):
        yield "termination", box(side*2.6,-.175,0,1.80,1.49,.12).val()
        yield "termination", box(side*3.15,-.31,.12,.19,2.41,1.91).val()
        yield "termination", box(side*2.65,-.31,1.94,1.18,2.41,.10).val()
        yield "coating", box(side*2.52,-2.,.13,2.46,1.15,1.77).edges("|Z").fillet(.09).val()
        yield "coating", box(side*3.61,-.26,.28,.28,2.57,1.42).val()
    yield "coating", box(0,-1.87,.54,2.62,1.41,.44).val()
    for x in (-.75,-.25,.25,.75):
        path = [(-1.68,1.3), (1.26,1.3), (1.43,.28), (1.7,0),
                (2.575,0), (2.575,.14), (1.76,.14), (1.59,.34), (1.38,1.49), (-1.68,1.49)]
        yield "termination", cq.Workplane("YZ", origin=(x-.1,0,0)).polyline(path).close().extrude(.2).val()
