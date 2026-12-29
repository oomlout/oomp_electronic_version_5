"""Adafruit 5001, ANO drawing and X1 board coordinates."""
PART = "electronic_switch_rotary_encoder_12_pulse_5_way_through_hole_adafruit_5001"
PACKAGE = "ano_navigation"
MPN = "5001"
REVIEWED_FOOTPRINT = "OOMP_Custom:" + PART
ONLINE_DRAWING = "https://cdn-shop.adafruit.com/product-files/5001/ANO+Encoder.jpg"
BOUNDS = [34.4, 34.4, 9.5]
MATERIALS = {"coating": ("plastic", [.014, .013, .016], .155),
             "ceramic": ("plastic", [.029, .026, .029], .44),
             "termination": ("metal", [.71, .69, .65], .31)}


def solids():
    import cadquery as cq

    def disc(r, z, height, bore=0):
        profile = cq.Workplane("XY", origin=(0, 0, z)).circle(r)
        return (profile.circle(bore) if bore else profile).extrude(height)

    base = disc(17.20, 1.38, 1.12).edges().fillet(.17)
    plate = cq.Workplane("XY").polygon(8, 33.2).extrude(1.38).edges("|Z").fillet(.53)
    for x, y in [(15, 0), (0, 15), (-15, 0), (0, -15)]:
        bore = disc(1.47, -.1, 2.54).translate((x, y, 0))
        plate, base = plate.cut(bore), base.cut(bore)
    # Preserve cardinal extrema when tessellating the round flange.
    quadrant = cq.Workplane("XY", origin=(9, 9, 1)).box(18, 18, 5)
    quarter = base.union(plate).intersect(quadrant).val()
    for angle in range(0, 360, 90):
        yield "ceramic", quarter.rotate((0, 0, 0), (0, 0, 1), angle)
    rim = disc(16., 2.5, 3.1, 11.72).edges().fillet(.29)
    arrow = (cq.Workplane("XY", origin=(0, 0, 5.33))
             .polyline([(13., -.78), (15.11, 0), (13., .78)]).close().extrude(.5))
    for angle in range(45, 360, 90):
        rim = rim.cut(arrow.rotate((0, 0, 0), (0, 0, 1), angle))
    yield "coating", rim.val()
    wheel = disc(11.45, 2.5, 3.12, 4.32).edges().fillet(.23)
    dots = cq.Workplane("XY", origin=(0, 0, 5.84)).polarArray(9.68, 0, 360, 16).sphere(.49)
    yield "coating", wheel.cut(dots).val()
    yield "coating", disc(4.05, 2.50, 3.50).edges(">Z").fillet(.43).val()
    for y in (-4.50, 4.50):
        yield "ceramic", disc(.75, -1., 1.14).translate((0, y, 0)).edges("<Z").fillet(.18).val()
    coords = [('A',0,-9.26),('B',9.26,0),('COM_A',0,9.26),('COM_B',-13.67,-9.07),('S1',-1.57,0),('S2',-5.2,-16.16),('S3',13.97,-8.87),('S4',5.2,16.16),('S5',-13.97,8.87)]
    for name, x, y in coords:
        pin = cq.Workplane("XY", origin=(0, 0, -1.35)).box(1.2, .2, 4.3)
        angle = 45 if name in ("A", "COM_A", "S3", "S5") else -45
        yield "termination", (pin.edges("|Y and <Z").fillet(.31)
                              .rotate((0, 0, 0), (0, 0, 1), angle).translate((x, -y, 0)).val())
