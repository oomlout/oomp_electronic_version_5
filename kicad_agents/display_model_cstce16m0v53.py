"""Murata CSTCE16M0V53-R0 representative cap and V-series terminal pitch."""
PART = "electronic_crystal_3213_surface_mount_3_pin_ceramic_resonator_16_mhz_15_pf_murata_electronics_cstce16m0v53_r0"
PACKAGE = "cstce16m0v53"
BOUNDS = [3.2, 1.3, 1.0]
PAGE = 7
MATERIALS = {
    "ceramic": ("plastic", [.68, .66, .55], .36),
    "pin_indicator": ("metal", [.82, .66, .35], .26),
    "termination": ("metal", [.57, .55, .48], .39),
}


def solids():
    import cadquery as cq
    # Terminal widths are illustrative, based on the recommended V-series lands.
    yield "ceramic", (cq.Workplane("XY").box(3.2, 1.27, .375)
                      .edges("|Z").fillet(.04).translate((0, 0, .2125)).val())
    for x in (-.95, 0, .95):
        ring = cq.Workplane("XY").box(.30, 1.30, .413).translate((x, 0, .2065))
        yield "pin_indicator", ring.edges("|X").fillet(.034).val()
    cap = cq.Workplane("XY").box(2.96, 1.07, .59).translate((0, 0, .705))
    yield "termination", cap.edges("|Z").fillet(.14).edges(">Z").fillet(.08).val()
