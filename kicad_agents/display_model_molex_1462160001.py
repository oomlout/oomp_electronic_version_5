"""Molex SD-146216-001. Decorative LDS geometry only, not an RF model."""
PART = "electronic_antenna_chip_11_8_mm_x_11_5_mm_1_575_ghz_molex_1462160001"
PACKAGE = "molex_1462160001"
PAGE = 1
BOUNDS = [11.8, 11.5, 5.95]
MATERIALS = {"coating": ("plastic", [.048, .042, .044], .44),
             "termination": ("metal", [.82, .535, .154], .32)}


def solids():
    import cadquery as cq

    def slab(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, c, centered=(True, True, False))

    def shell(inset):
        return (cq.Workplane("XY", origin=(0, 0, .015))
                .rect(11.8-inset, 11.5-inset).workplane(offset=5.92)
                .rect(11.51-inset, 11.21-inset).loft(ruled=True))

    body = shell(.03)
    yield "coating", body.union(slab(0, 0, .015, 11.8, 11.5, .015)).val()
    skin = shell(0).cut(body)
    for x, y, a, b in ((-3.91, 5., 2.6, 1.), (-3.91, -5., 2.6, 1.),
                        (3.91, 5., 2.6, .77), (5.18, -3.4, .91, 1.),
                        (3.55, -5., 1., 1.21)):
        yield "termination", slab(x, y, 0, a, b, .016).val()
    top = slab(0, 0, 5.935, 11.51, 11.21, .015)
    for x, y, a, b in ((-.95, -.96, 5.44, 5.44), (4., .32, .84, 10.57),
                        (.12, 3.70, 8., .84), (-3.46, 3.18, .84, 1.17)):
        top = top.cut(slab(x, y, 5.92, a, b, .05))
    yield "termination", top.val()
    for x, y, a, b in ((5.76, -3.40, .53, 1.40), (4.88, -5.66, 1.71, .42),
                        (3.55, -5.66, 1., .42)):
        yield "termination", skin.intersect(slab(x, y, .03, a, b, 6.)).val()
