"""Molex FD19 display from 2005281000-SD Rev C, front toward negative Y."""
PART = "electronic_connector_fpc_1_mm_pitch_surface_mount_15_pin_right_angle_bottom_contact_flip_lock_molex_200528_0150"
PACKAGE = "molex_200528_0150"
PAGE = 5
BOUNDS = [21.0, 5.30, 1.90]
MATERIALS = {
    "resin": ("plastic", [.756, .670, .510], .38),
    "latch": ("plastic", [.016, .015, .014], .31),
    "gold": ("metal", [.88, .564, .208], .23),
    "termination": ("metal", [.634, .611, .576], .31),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # A = 20.20. The front shelf carries the fifteen exposed contact beams.
    housing = box(0, .625, .15, 20.20, 3.95, 1.75).edges().fillet(.065)
    housing = housing.cut(box(0, -.48, .82, 18.76, 2.15, 1.45))
    housing = housing.cut(box(0, .18, .45, 16.1, 3.32, .50))
    for x in range(-7, 8):
        housing = housing.cut(box(x, 2.48, .1, .25, .68, 1.95))
    for side in (-1, 1):
        housing = housing.cut(box(side * 10.15, -.205, .11, .56, 1.12, 1.18))
    yield "resin", housing.val()

    # C = 18.60. Front-flip black actuator with shallow central fingernail recess.
    latch = box(0, -1.07, .944, 18.60, 3.16, .956).edges().fillet(.064)
    latch = latch.cut(box(0, -2.68, 1.794, 10.6, .34, .30).edges("|Z").fillet(.13))
    for x in range(-7, 8):
        latch = latch.cut(box(x, .405, .92, .31, .48, 1.14))
    yield "latch", latch.val()

    # Approximate spring profile. B = 14.00 contact span on 1 mm centres.
    for x in range(-7, 8):
        tail = box(x, 2.41, 0, .15, .48, .15)
        tail = tail.union(box(x, 2.24, .05, .15, .15, 1.69))
        tail = tail.union(box(x, 1.315, 1.57, .15, 1.99, .17))
        yield "gold", tail.val()
        beam = (cq.Workplane("YZ", origin=(x - .075, 0, 0))
                .moveTo(-1.26, .45).lineTo(-.99, .584).lineTo(.37, .615).lineTo(.70, .45)
                .close().extrude(.15))
        yield "gold", beam.val()
    for side in (-1, 1):
        foot = box(side * 9.84, -.15, 0, 1.32, .90, .15)
        leg = box(side * 9.98, -.15, .095, .15, .90, 1.05)
        yield "termination", foot.union(leg).val()
