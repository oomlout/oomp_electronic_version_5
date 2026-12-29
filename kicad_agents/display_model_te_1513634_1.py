"""TE 1513634-1, catalogue 4-1773459-2. Display surfaces only."""
PART = "electronic_antenna_puck_16_mm_diameter_1_575_ghz_te_connectivity_1513634_1"
PACKAGE = "te_1513634_1"
PAGE = 2
BOUNDS = [16., 16., 6.05]
MARKING = dict(policy="illustrative_literal", text="PN:1513634-1", physical_aspect=True,
               maximum_width_mm=9.9, maximum_height_mm=1.0, rotation_degrees=270)
INK = ("plastic", [.012, .013, .014], .39)
MATERIALS = {"coating": ("plastic", [.042, .043, .041], .52),
             "termination": ("metal", [.71, .68, .61], .31)}


def solids():
    import cadquery as cq
    from math import sin, cos, radians

    def block(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, c, centered=(True, True, False))

    def disk(radius, z, depth):
        return cq.Workplane("XY", origin=(0, 0, z)).circle(radius).extrude(depth)

    # Rotate the approximate dimensions view clockwise into mounting-guide orientation.
    case = disk(8., .08, 5.93).cut(disk(7.35, -.01, 5.24))
    notch = block(-3.62, -7.1, -.1, 2.82, 4.5, 5.33)
    case = case.cut(notch).cut(block(0, -8.4, 0, 4.8, 1.5, 6.2))
    case = case.cut(block(0, -7.26, 4.95, .76, 1., .72).edges("|Y").fillet(.28))
    yield "coating", case.val()
    ring = disk(7.96, 6.01, .04).cut(disk(6.18, 6., .08))
    gap = cq.Workplane("XY", origin=(0, 0, 6.)).polyline([(0, 0), (-2.45, -9.), (-7.5, -9.)]).close().extrude(.08)
    ring = ring.cut(gap).cut(block(0, -8.4, 6., 4.8, 1.5, .08))
    for angle in (0, 60, 120, 180, 232, 270):
        a = radians(angle)
        radius = 6.7 if angle == 270 else 7.06
        hole = disk(.42 if angle == 270 else .54, 6., .08)
        ring = ring.cut(hole.translate((radius*cos(a), radius*sin(a), 0)))
    yield "termination", ring.val()
    plate = block(0, -7.825, .08, 4.34, .35, 5.93)
    yield "termination", plate.cut(block(0, -7.825, 4.95, .76, .5, 1.24).edges("|Y").fillet(.28)).val()
    for x, y, angle, width in ((-1.2, -7.03, 0, 1.55), (1.75, -7.25, 0, .71),
                               (-6.4432, 3.72, 60, 1.38), (6.4432, 3.72, -60, 1.38)):
        land = block(0, 0, 0, width, 1.38 if angle == 0 else .92, .08).edges("|Z").fillet(.08)
        yield "termination", land.rotate((0, 0, 0), (0, 0, 1), angle).translate((x, y, 0)).val()
