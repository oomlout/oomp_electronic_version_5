"""TDK FG18 p.32. Dipped ceramic laid flat, with nominal 7 mm free leads."""
PART = "electronic_capacitor_2_5_mm_pitch_ceramic_radial_1_micro_farad_25_volt_tdk_fg18x7r1e105krt00"
PACKAGE = "tdk_fg18"
BOUNDS = [4., 12.5, 2.5]
PAGE = 32
MATERIALS = {"coating": ("plastic", [.018, .073, .34], .32),
             "termination": ("metal", [.70, .68, .59], .28)}


def solids():
    import cadquery as cq

    dip = (cq.Workplane("XZ", origin=(0, 6.25, 1.25)).ellipse(.36, .40)
           .workplane(offset=.15).ellipse(.97, .89)
           .workplane(offset=.55).ellipse(1.32, 1.19)
           .workplane(offset=.50).ellipse(1.68, 1.25)
           .workplane(offset=.62).ellipse(2., 1.06)
           .workplane(offset=.48).ellipse(1.99, .69)
           .workplane(offset=.43).ellipse(1.77, .61).loft(ruled=True))
    cut = cq.Workplane("XY").center(0, -1.57).circle(5.36).extrude(3.)
    yield "coating", dip.cut(cut).val()
    path = (cq.Workplane("XY", origin=(0., 0., 1.25)).moveTo(1.25, -6.25)
            .lineTo(1.25, .75).spline([(1.33, 1.25), (1.65, 1.78), (1.74, 2.12), (1.50, 3.88)],
                                 tangents=[(0, 1), (0, 1)], includeCurrent=True))
    pin = cq.Workplane("XZ", origin=(1.25, -6.25, 1.25)).circle(.25).sweep(path, transition="round")
    yield "termination", pin.val()
    yield "termination", pin.mirror("YZ").val()
