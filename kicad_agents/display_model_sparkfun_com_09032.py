"""SparkFun COM-09032. Neutral photo-scale illustration, PCB top Z=0."""
PART = "electronic_potentiometer_joystick_27_mm_10000_ohm_sparkfun_com_09032"
PACKAGE = "sparkfun_com_09032"
BOUNDS = [27., 27.5, 36.]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.018, .019, .022], .47),
             "grip": ("plastic", [.044, .046, .052], .71),
             "carrier": ("plastic", [.013, .33, .36], .39),
             "base": ("plastic", [.86, .81, .67], .43),
             "termination": ("metal", [.71, .68, .63], .31),
             "track": ("metal", [.39, .18, .059], .43)}


def solids():
    import cadquery as cq

    def block(w, d, h, x, y, bottom, radius=0):
        solid = cq.Workplane("XY").box(w, d, h).translate((x, y, bottom + h/2))
        return (solid.edges("|Z").fillet(radius) if radius else solid).val()

    # Moulded foot, folded cage, and corner stakes.
    yield "base", block(15.3, 16., 2.7, 0, -.4, 0, .7)
    yield "termination", block(15.6, 16., 8.2, 0, -.4, 2.7, .85)
    for x in (-7.62, 7.62):
        for y in (-6.6675, 6.6675):
            yield "termination", block(.48, 1.10, 10., x, y, -4.5)
    # Two adjacent potentiometers. Rotate the lower one to the left side.
    for angle in (0, -90):
        def orient(obj):
            return obj.rotate((0, 0, 0), (0, 0, 1), angle)

        yield "carrier", orient(block(9.7, 3.3, 9.5, 0, -9.9, 0, .47))
        face = cq.Workplane("XZ", origin=(0, -11.55, 5))
        yield "track", orient(face.circle(3.9).circle(2.5).extrude(.1).val())
        yield "base", orient(face.circle(1.8).extrude(.32).val())
        yield "termination", orient(block(.55, .5, 2.4, 0, -11.8, 3.8))
        for x in (-2.54, 0, 2.54):
            yield "termination", orient(block(.5, .29, 4., x, -10.16, -4.))
    yield "base", block(9., 6.7, 1.45, 0, 10.65, 0, .55)
    yield "coating", block(7., 5.6, 3., 0, 10.65, 1.45, .4)
    yield "base", cq.Workplane("XY", origin=(0, 10.65, 4.45)).circle(1.45).extrude(1.).val()
    yield "termination", block(2., 4.9, .38, 0, 9., 5.45)
    for x in (-3.175, 3.175):
        for y in (7.62, 12.7):
            yield "termination", block(.48, .26, 4.4, x, y, -3.95)
    # Hollow skirt, neck and rounded thumb pad, from the side photograph.
    cap = (cq.Workplane("XZ").moveTo(0, 10.9).lineTo(3.6, 10.9).lineTo(3.6, 18.9)
           .threePointArc((9., 16.), (12.7, 10.)).lineTo(13.5, 10.)
           .threePointArc((10.95, 16.6), (5.25, 20.1)).lineTo(5.25, 24.)
           .lineTo(0, 24.).close().revolve(90))
    for turn in range(0, 360, 90):
        yield "coating", cap.val().rotate((0, 0, 0), (0, 0, 1), turn)
    grip = (cq.Workplane("XZ").moveTo(0, 24.).lineTo(5.25, 24.)
            .threePointArc((7.9, 24.45), (9.65, 25.25))
            .threePointArc((10., 26.5), (9.35, 28.55))
            .threePointArc((5.5, 30.5435788), (0, 31.5)).close().revolve())
    yield "grip", grip.val()
