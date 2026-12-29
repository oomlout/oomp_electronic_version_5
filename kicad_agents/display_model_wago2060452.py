"""WAGO 2060-452/998-404, drawing p.2. Wire openings face +X."""
PART = "electronic_connector_terminal_block_4_mm_surface_mount_2_pin_right_angle_push_in_wago_2060_452_998_404"
PACKAGE = "wago_2060_452"
BOUNDS = [13.1, 7.9, 4.5]
PAGE = 2
MATERIALS = {"shell": ("plastic", [.88, .87, .82], .36),
             "key": ("plastic", [.96, .95, .91], .40),
             "clamp": ("metal", [.31, .29, .26], .43),
             "termination": ("metal", [.67, .65, .62], .29)}


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, c)

    profile = [(-6.15, .15), (6.55, .15), (6.55, 1.2), (5., 4.),
               (.45, 4.), (.12, 4.45), (-3.1, 4.45), (-5.3, 4.), (-6.15, 3.3)]
    body = (cq.Workplane("XZ", origin=(0, 3.95, 0)).polyline(profile).close()
            .extrude(7.9).edges("|Y").fillet(.14))
    for y in (-2., 2.):
        body = body.cut(box(-3., y, 4.4, 6.05, 3.1, 2.4))
        bore = cq.Workplane("YZ", origin=(1., y, 1.85))
        body = body.union(bore.circle(1.78).extrude(5.55))
        body = body.cut(bore.circle(1.37).extrude(5.7))
        body = body.cut(cq.Solid.makeCone(1.36, 1.67, 1.65, (4.94, y, 1.85), (1, 0, 0)))
        yield "clamp", box(1.74, y, 1.85, .25, 2.15, 1.75).val()
        key = box(-3., y, 3.8, 5.55, 2.3, 1.24).edges().fillet(.21)
        key = key.cut(box(-1.24, y, 4.47, .46, 2.6, .6))
        key = key.cut(cq.Workplane("XY", origin=(-1.24, y, 4.12)).circle(.57).extrude(.6))
        yield "key", key.val()
        for x, length in ((4.55, 4.), (-5.67, 1.76)):
            yield "termination", box(x, y, .1, length, 1.2, .2).edges("|Z").fillet(.15).val()
    yield "shell", body.val()
    for label, y in (("WAGO", -2.47), ("2060", -1.55)):
        letters = (cq.Workplane("XY").text(label, .8, .08, font="Arial", kind="bold")
                   .rotate((0, 0, 0), (0, 0, 1), 180).translate((-3.74, y, 4.42)))
        yield "key", letters.val()
