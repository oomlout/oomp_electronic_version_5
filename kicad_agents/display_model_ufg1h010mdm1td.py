"""Nichicon UFG 5 mm envelope with illustrative side ratings and clipped leads."""
PART = "electronic_capacitor_5_mm_diameter_11_mm_tall_electrolytic_1_micro_farad_50_volt_nichicon_ufg1h010mdm1td"
PACKAGE = "ufg1h010mdm1td"
BOUNDS = [5., 5., 13.]
PAGE = 3
MATERIALS = {"coating": ("metal", [.84, .55, .16], .32),
             "termination": ("metal", [.60, .59, .55], .33),
             "legend": ("plastic", [.016, .012, .009], .46),
             "seal": ("plastic", [.026, .026, .025], .5)}


def solids():
    import cadquery as cq

    for x in (-1.25, 1.25):
        yield "termination", cq.Workplane("XY", origin=(x, 0, 0)).circle(.3).extrude(2.08).val()
    yield "seal", cq.Workplane("XY", origin=(0, 0, 2)).circle(2.07).extrude(.2).val()
    yield "termination", cq.Workplane("XY", origin=(0, 0, 12.62)).circle(2.07).extrude(.28).val()
    profile = (cq.Workplane("XZ").moveTo(2.07, 2).lineTo(2.24, 2)
               .threePointArc((2.42384776, 2.07615224), (2.5, 2.26)).lineTo(2.5, 3.25)
               .threePointArc((2.28, 3.65), (2.5, 4.05)).lineTo(2.5, 12.7)
               .threePointArc((2.41213203, 12.91213203), (2.2, 13))
               .lineTo(2.07, 13).close().revolve())
    stripe = (cq.Workplane("XY").polyline([(0, 0), (5, -1.6), (5, 1.6)])
              .close().extrude(16))
    for z in (5.6, 8.5, 11.4):
        dash = cq.Workplane("XY").box(2, .36, 1.65).translate((2.5, 0, z))
        stripe = stripe.cut(dash)
    # Split at all four extrema to preserve the diameter after meshing.
    for role, shape in [("coating", profile.cut(stripe)), ("legend", profile.intersect(stripe))]:
        for u in ((1, -1) if role == "coating" else (1,)):
            for v in (1, -1):
                corner = cq.Workplane("XY").box(6, 6, 17).translate((u * 3, v * 3, 8))
                yield role, shape.intersect(corner).val()
    # Project the lettering onto the cylinder by intersecting a thin outer layer.
    shell = cq.Workplane("XY").circle(2.5).circle(2.47).extrude(15)
    plane = cq.Plane(origin=(0, -2.2, 8.35), xDir=(0, 0, 1), normal=(0, -1, 0))
    word = cq.Workplane(plane).text("1µF 50V", 1.12, .4, font="Arial", combine=False)
    for char in word.val().Solids():
        glyph = shell.intersect(char).val().translate((0, -.006, 0))
        yield "legend", glyph.rotate((0, 0, 0), (0, 0, 1), 22)
