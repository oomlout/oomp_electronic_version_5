"""Eaton HV0810 envelope with illustrative side ratings and clipped leads."""
PART = "electronic_capacitor_8_mm_diameter_13_5_mm_tall_supercapacitor_1_farad_2_7_volt_eaton_hv0810_2r7105_r"
PACKAGE = "hv0810"
BOUNDS = [8., 8., 15.5]
PAGE = 3
MATERIALS = {"coating": ("plastic", [.018, .104, .065], .32),
             "termination": ("metal", [.60, .59, .55], .33),
             "legend": ("plastic", [.68, .68, .62], .46),
             "seal": ("plastic", [.026, .026, .025], .5)}


def solids():
    import cadquery as cq

    for x in (-1.75, 1.75):
        yield "termination", cq.Workplane("XY", origin=(x, 0, 0)).circle(.25).extrude(2.08).val()
    yield "seal", cq.Workplane("XY", origin=(0, 0, 2)).circle(3.45).extrude(.2).val()
    yield "termination", cq.Workplane("XY", origin=(0, 0, 15.12)).circle(3.45).extrude(.28).val()
    profile = (cq.Workplane("XZ").moveTo(3.45, 2).lineTo(3.67, 2)
               .threePointArc((3.9, 2.1), (4, 2.33)).lineTo(4, 3.25)
               .threePointArc((3.76, 3.65), (4, 4.05)).lineTo(4, 15.10)
               .threePointArc((3.883, 15.383), (3.6, 15.5))
               .lineTo(3.45, 15.5).close().revolve())
    stripe = (cq.Workplane("XY").polyline([(0, 0), (5, -1.6), (5, 1.6)])
              .close().extrude(16))
    for z in (5.9, 9.6, 13.3):
        dash = cq.Workplane("XY").box(2, .52, 2.35).translate((4, 0, z))
        stripe = stripe.cut(dash)
    # Split at all four extrema to preserve the diameter after meshing.
    for role, shape in [("coating", profile.cut(stripe)), ("legend", profile.intersect(stripe))]:
        for u in ((1, -1) if role == "coating" else (1,)):
            for v in (1, -1):
                corner = cq.Workplane("XY").box(6, 6, 17).translate((u * 3, v * 3, 8))
                yield role, shape.intersect(corner).val()
    # Project the lettering onto the cylinder by intersecting a thin outer layer.
    shell = cq.Workplane("XY").circle(4).circle(3.97).extrude(15)
    plane = cq.Plane(origin=(0, -3.7, 9.7), xDir=(0, 0, 1), normal=(0, -1, 0))
    word = cq.Workplane(plane).text("2.7V 1F", 1.38, .4, font="Arial", combine=False)
    for char in word.val().Solids():
        glyph = shell.intersect(char).val().translate((0, -.006, 0))
        yield "legend", glyph.rotate((0, 0, 0), (0, 0, 1), 22)
