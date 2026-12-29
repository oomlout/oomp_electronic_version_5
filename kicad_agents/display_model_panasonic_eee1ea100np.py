"""Panasonic S series bipolar D case. No negative stripe or polarity mark."""
PART = "electronic_capacitor_6_3_mm_diameter_5_4_mm_tall_electrolytic_10_micro_farad_25_volt_panasonic_eee1ea100np"
PACKAGE = "panasonic_d_bipolar"
PAGE = 1
BOUNDS = [7.8, 6.6, 5.4]
MARKING = dict(policy="verified_literal", text="10\n25 S.", maximum_width_mm=3.53,
               maximum_height_mm=2.15, offset_y_mm=.38)
INK = ("plastic", [.013, .012, .014], .49)
MATERIALS = {"coating": ("metal", [.68, .69, .71], .37),
             "termination": ("metal", [.55, .53, .51], .28),
             "base": ("plastic", [.019, .020, .021], .44)}


def solids():
    import cadquery as cq

    base = (cq.Workplane("XY", origin=(0, 0, .15))
            .polyline([(-3.3, -2.1), (-2.1, -3.3), (3.3, -3.3), (3.3, 3.3),
                       (-2.1, 3.3), (-3.3, 2.1)]).close().extrude(.56)
            .edges("|Z").fillet(.13))
    for side in (-1, 1):
        tab = cq.Workplane("XY").box(3, .65, .26).translate((side*2.4, 0, .13))
        base = base.cut(tab)
        yield "termination", tab.edges("|X").fillet(.045).val()
    yield "base", base.val()
    can = (cq.Workplane("XZ").moveTo(0, .71).lineTo(2.95, .71)
           .threePointArc((3.09, .77), (3.15, .91)).lineTo(3.15, 1.23)
           .threePointArc((3.02, 1.48), (3.15, 1.73)).lineTo(3.15, 5.05)
           .threePointArc((3.0475, 5.2975), (2.8, 5.4)).lineTo(0, 5.4)
           .close().revolve())
    yield "coating", can.val()
