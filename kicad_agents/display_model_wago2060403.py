"""WAGO 2060-403/998-404, drawing p.2. Wire openings face +X."""
PART = "electronic_connector_terminal_block_4_mm_surface_mount_3_pin_right_angle_push_in_wago_2060_403_998_404"
PACKAGE = "wago_2060_403"
BOUNDS = [13.1, 11.9, 4.5]
PAGE = 2
MATERIALS = {"shell": ("plastic", [.69, .68, .63], .36),
             "key": ("plastic", [.75, .74, .7], .40),
             "clamp": ("metal", [.31, .29, .26], .43),
             "termination": ("metal", [.67, .65, .62], .29)}


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, c)

    profile = [(-4.95, .15), (6.55, .15), (6.55, 1.2), (5., 4.),
               (.45, 4.), (.12, 4.45), (-3.1, 4.45), (-4.75, 4.), (-4.95, 3.3)]
    body = (cq.Workplane("XZ", origin=(0, 5.95, 0)).polyline(profile).close()
            .extrude(11.9).edges("|Y").fillet(.14))
    for y in (-4., 0., 4.):
        body = body.cut(box(-3., y, 4.4, 6.05, 3.1, 2.4))
        bore = cq.Workplane("YZ", origin=(1., y, 1.85))
        body = body.union(bore.circle(1.78).extrude(5.55))
        body = body.cut(bore.circle(1.37).extrude(5.7))
        body = body.cut(cq.Solid.makeCone(1.36, 1.67, 1.65, (4.94, y, 1.85), (1, 0, 0)))
        yield "clamp", box(1.74, y, 1.85, .25, 2.15, 1.75).val()
        key = box(-2.42, y, 3.88, 4.65, 2.3, 1.24).edges().fillet(.21)
        key = key.cut(box(-1.24, y, 4.55, .46, 2.6, .6))
        key = key.cut(cq.Workplane("XY", origin=(-1.24, y, 4.20)).circle(.57).extrude(.6))
        yield "key", key.val()
        for x, length in ((4.55, 4.), (-5.67, 1.76)):
            yield "termination", box(x, y, .1, length, 1.2, .2).edges("|Z").fillet(.15).val()
    yield "shell", body.val()
