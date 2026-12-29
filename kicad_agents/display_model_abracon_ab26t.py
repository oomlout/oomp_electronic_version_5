"""AB26T horizontal installation, formed and trimmed leads. Maximum can envelope."""
PART = "electronic_crystal_dt_26_through_hole_2_pin_32_768_khz_12_5_pf_35000_ohm_esr_abracon_ab26t_32_768khz"
PACKAGE = "ab26t_horizontal"
PAGE = 1
BOUNDS = [2.8, 9.93, 4.2]
MATERIALS = {
    "coating": ("metal", [.64, .62, .56], .23),
    "ceramic": ("plastic", [.057, .032, .024], .39),
    "termination": ("metal", [.64, .64, .62], .25),
}


def solids():
    import cadquery as cq

    def disc(start, length, radius):
        return cq.Workplane("XZ", origin=(0, start, 1.05)).circle(radius).extrude(-length)

    can = disc(3.6, 6.2, 1.05).edges(">Y").fillet(.14)
    can = can.cut(disc(3.54, .22, .88)).edges("<Y").fillet(.07)
    yield "coating", can.val()
    yield "ceramic", disc(3.71, .05, .88).val()
    for side in (-1, 1):
        # Round transition between spread and bend, no change in wire diameter.
        x = side * 1.27
        lead = (cq.Workplane("YZ", origin=(x, 0, 0)).moveTo(0, -2.10)
                .lineTo(0, .65).tangentArcPoint((.40, .40)))
        yield "termination", cq.Workplane("XY", origin=(x, 0, -2.1)).circle(.13).sweep(lead).val()
        spread = (cq.Workplane("XY", origin=(0, 0, 1.05)).moveTo(x, .40).lineTo(x, .42)
                  .tangentArcPoint((-.435*side, .79)).tangentArcPoint((-.435*side, .79))
                  .lineTo(.40*side, 3.71))
        wire = cq.Workplane("XZ", origin=(x, .40, 1.05)).circle(.13).sweep(spread)
        yield "termination", wire.val()
