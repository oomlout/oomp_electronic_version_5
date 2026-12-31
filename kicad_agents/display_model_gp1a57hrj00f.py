"""Sharp GP1A57HRJ00F, p. 2. Display geometry with approximate optical recesses."""
PART = "electronic_sensor_transmissive_optical_10_mm_gap_through_hole_sharp_gp1a57hrj00f"
PACKAGE = "gp1a57hrj00f"
BOUNDS = [18.6, 5.0, 19.2]
PAGE = 2
MATERIALS = {"coating": ("plastic", [.023, .021, .026], .40),
             "termination": ("metal", [.71, .72, .73], .26),
             "window": ("lens", [.052, .017, .027], .16)}


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, c)

    fork = box(0, 0, 11.6, 18.6, 5, 15.2).cut(box(0, 0, 13.5, 10, 6, 13))
    fork = fork.edges("|X and >Z").chamfer(.22).edges("|Z").fillet(.08)
    for s, aperture in [(-1, 2.9), (1, 1.8)]:
        fork = fork.cut(box(s * 5.15, 0, 16.7, .40, aperture, 3.55))
        yield "window", box(s * 5.29, 0, 16.7, .12, aperture, 3.55).val()
    yield "coating", fork.val()
    for x, y, radius, h in [(0, 0, .75, 1.5), (-8.95, 2, .35, .7)]:
        key = cq.Workplane("XY", origin=(x, y, 4 - h)).circle(radius).extrude(h)
        yield "coating", key.edges("<Z").chamfer(.12).val()
    for x, y in [(-7.6, 1.27), (-7.6, -1.27), (7.6, -1.27), (6.1, 0), (7.6, 1.27)]:
        yield "termination", box(x, y, 2, .40, .45, 4).edges("|Z").fillet(.02).val()
