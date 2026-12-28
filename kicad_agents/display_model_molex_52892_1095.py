"""Display approximation from the two Adafruit IC1 patterns and series illustration."""
PART = "electronic_connector_fpc_0_5_mm_pitch_surface_mount_10_pin_right_angle_bottom_contact_flip_lock_molex_52892_1095"
PACKAGE = "molex_52892_1095"
BOUNDS = [10.8, 5.6, 2]
PAGE = 1
MATERIALS = {
    "resin": ("plastic", [.82, .78, .67], .42),
    "latch": ("plastic", [.044, .039, .038], .42),
    "termination": ("metal", [.58, .56, .56], .28),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, .1, .12, 9.6, 4.4, 1.73).edges().fillet(.07)
    body = body.cut(box(0, -1.32, .45, 5.9, 3.18, 1.6))
    body = body.cut(box(0, -.93, .83, 7.4, 2.7, 1.4))
    yield "resin", body.val()
    yield "latch", box(0, -.87, 1.02, 7.25, 2.15, .77).edges().fillet(.08).val()
    yield "latch", box(0, -1.62, 1.79, 5.88, .45, .21).edges(">Z").fillet(.064).val()
    for i in range(10):
        x = (i-4.5)*.5
        yield "termination", box(x, -2.65, 0, .20, 1.30, .12).val()
        yield "termination", box(x, -1.4, .45, .21, 1.4, .16).edges(">Z").fillet(.042).val()
    for side in (-1, 1):
        yield "termination", box(4.8*side, .25, 0, 1.20, 1.68, .12).val()
        yield "termination", box(4.86*side, .25, .12, .12, 1.68, 1.09).val()
