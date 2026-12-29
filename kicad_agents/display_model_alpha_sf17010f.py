"""Taiwan Alpha SLH-232-104 switch. Loose nuts and washers excluded."""
PART = "electronic_switch_stomp_3pdt_latching_through_hole_taiwan_alpha_sf17010f_0302_21r_l"
PACKAGE = "alpha_sf17010f"
PAGE = 2
BOUNDS = [19.6, 17., 41.2]
MATERIALS = {"coating": ("plastic", [.019, .019, .022], .48),
             "chrome": ("metal", [.79, .77, .73], .20),
             "termination": ("metal", [.68, .67, .63], .34)}


def solids():
    import cadquery as cq

    def disc(radius, z, h, bevel=0.):
        shape = cq.Workplane("XY").circle(radius).extrude(h)
        if bevel:
            shape = shape.edges().fillet(bevel)
        return shape.translate((0, 0, z)).val()

    def block(w, d, z, h, radius, x=0., y=0.):
        return (cq.Workplane("XY").box(w, d, h).edges("|Z").fillet(radius)
                .translate((x, y, z + h/2)).val())

    yield "coating", block(18.6, 16.8, 4.2, 14.2, .36)
    for x in (-8.65, 8.65):
        for y in (-7.75, 7.75):
            yield "coating", block(1.25, 1.25, 3., 1.2, .18, x, y)
    for x in (-5.3, 0., 5.3):
        for y in (-4.8, 0., 4.8):
            yield "termination", block(1., .8, 0., 4.2, .21, x, y)
    yield "chrome", block(19.6, 17., 18.4, .6, .28)
    for side in (-1, 1):
        yield "chrome", block(.50, 16.9, 15.7, 2.7, .1, side*9.55)
        for y in (-5.6, 5.6):
            yield "chrome", block(.50, 1.1, 13.4, 2.3, .12, side*9.55, y)
    yield "chrome", disc(7.2, 19., .70, .2)
    yield "chrome", disc(5.65, 19.7, 11.5)
    for i in range(15):
        ring = (cq.Workplane("XZ").polyline([(5.65, -.31), (6., -.06), (6., .06), (5.65, .31)])
                .close().revolve().val().translate((0, 0, 20.05 + i*.75)))
        yield "chrome", ring
    yield "chrome", disc(3.95, 31.2, 5.)
    yield "chrome", disc(5., 36.2, 5., .38)
