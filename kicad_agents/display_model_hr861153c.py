"""HanRun HR861153C Rev 00 p. 2. Port at -Y. Shield springs illustrative."""
PART = "electronic_connector_rj45_8p8c_through_hole_right_angle_poe_hanrun_hr861153c"
PACKAGE = "hr861153c"
PAGE = 2
BOUNDS = [17.98, 21.6, 18.26]
MARKING = dict(policy="verified_literal", text="HanRun\nHR861153C", physical_aspect=True,
               maximum_width_mm=11.7, maximum_height_mm=4.75, offset_y_mm=4.85)
INK = ("metal", [.27, .15, .046], .56)
MATERIALS = {"coating": ("metal", [.54, .54, .53], .39),
             "ceramic": ("plastic", [.012, .012, .014], .39),
             "termination": ("metal", [.58, .57, .51], .35),
             "gold": ("metal", [.88, .52, .11], .28),
             "yellow": ("plastic", [.96, .76, .033], .24),
             "green": ("plastic", [.07, .44, .042], .24)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    shield = box(0, 0, 0, 16, 21.6, 13.95).edges("|Y").fillet(.27)
    shield = shield.cut(box(0, -.3, -.1, 15.48, 21.84, 13.78))
    insert = box(0, -.04, .09, 15.46, 21.12, 13.58)
    for z, w, h in ((3.72, 12.13, 8.57), (2.24, 6.8, 1.60), (1., 4.4, 1.3)):
        insert = insert.cut(box(0, -4.7, z, w, 13.5, h))
    for side, colour in ((-1, "yellow"), (1, "green")):
        x = side*5.65
        insert = insert.cut(box(x, -10., 1., 2.94, 2.1, 2.20))
        yield colour, box(x, -9.89, 1.04, 2.86, 1.79, 2.12).edges("|Y").fillet(.19).val()
        peg = cq.Workplane("XY", origin=(side*5.715, .12, 0)).circle(1.54).extrude(-3.05)
        yield "ceramic", peg.edges("<Z").chamfer(.34).cut(box(side*5.715, .12, -3.2, .54, 4., 2.8)).val()
        yield "termination", box(side*7.745, 3.17, -3.05, .32, 1.26, 3.05).val()
        shield = shield.cut(box(side*3, -7.95, 13.55, 2.24, 5.95, .65))
        leaf = [(-10.8, 13.67), (-7., 14.93), (-5.1, 14.7), (-5.1, 14.97),
                (-7., 15.21), (-10.8, 13.95)]
        yield "termination", cq.Workplane("YZ", origin=(side*3-1., 0, 0)).polyline(leaf).close().extrude(2.).val()
        spring = [(side*x, y) for x, y in [(8., -10.8), (8.99, -7.35), (8.66, -5.75),
                                           (8.43, -5.75), (8.74, -7.35), (7.76, -10.75)]]
        for z in (2.9, 8.25):
            shield = shield.cut(box(side*7.88, -8.12, z-.10, .5, 5.54, 2.76))
            yield "termination", cq.Workplane("XY", origin=(0, 0, z)).polyline(spring).close().extrude(2.55).val()
        for offset in (4.085, 6.625):
            yield "termination", box(side*offset, -3.96, -3.05, .47, .45, 3.14).val()
    yield "coating", shield.val()
    yield "ceramic", insert.val()
    for i in range(8):
        wire = cq.Solid.makeCylinder(.2, 10.40, ((i-3.5)*1.016, -8., 12.1), (0, 10.25, -1.75))
        yield "gold", wire
    for n in range(1, 11):
        if n != 8:
            yield "termination", box((n-5.5)*1.27, 9.01 if n%2 else 6.47, -3.05, .43, .36, 3.14).val()
