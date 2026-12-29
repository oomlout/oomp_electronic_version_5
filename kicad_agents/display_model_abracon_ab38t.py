"""AB38T horizontal installation, formed and trimmed leads. Maximum can envelope."""
PART = "electronic_crystal_dt_38_through_hole_2_pin_32_768_khz_12_5_pf_30000_ohm_esr_abracon_ab38t_32_768khz"
PACKAGE = "ab38t_horizontal"
PAGE = 2
BOUNDS = [3.2, 10.97, 5.7]
MATERIALS = {
    "coating": ("metal", [.64, .62, .56], .23),
    "ceramic": ("plastic", [.057, .032, .024], .39),
    "termination": ("metal", [.64, .64, .62], .25),
}


def solids():
    import cadquery as cq

    def disc(start, length, radius):
        return cq.Workplane("XZ", origin=(0, start, 1.6)).circle(radius).extrude(-length)

    can = disc(2.5, 8.3, 1.60).edges(">Y").fillet(.21)
    can = can.cut(disc(2.44, .22, 1.36)).edges("<Y").fillet(.07)
    yield "coating", can.val()
    yield "ceramic", disc(2.61, .05, 1.36).val()
    for side in (-1, 1):
        # Round transition between spread and bend, no change in wire diameter.
        x = side * 1.27
        lead = (cq.Workplane("YZ", origin=(x, 0, 0)).moveTo(0, -2.50)
                .lineTo(0, 1.0).tangentArcPoint((.60, .60)))
        yield "termination", cq.Workplane("XY", origin=(x, 0, -2.5)).circle(.17).sweep(lead).val()
        spread = (cq.Workplane("XY", origin=(0, 0, 1.6)).moveTo(x, .60).lineTo(x, .70)
                  .tangentArcPoint((-.435*side, .80)).tangentArcPoint((-.435*side, .80))
                  .lineTo(.40*side, 2.61))
        wire = cq.Workplane("XZ", origin=(x, .60, 1.60)).circle(.17).sweep(spread)
        yield "termination", wire.val()
