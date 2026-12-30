"""TKD M3225 p.10. Estimated seal section, dimensions in mm."""
PART = "electronic_crystal_3225_surface_mount_4_pin_20_mhz_10_pf_40_ohm_esr_tkd_sx32y020000ba1t001"
PACKAGE = "tkd_sx32y020"
PAGE = 1
BOUNDS = [3.2, 2.5, .7]
MARKING = dict(policy="verified_literal", text="20.000", physical_aspect=True,
               maximum_width_mm=1.88, maximum_height_mm=.42, offset_y_mm=.26)
INK = ("plastic", [.084, .079, .063], .55)
MATERIALS = {"coating": ("metal", [.67, .61, .55], .36),
             "ceramic": ("plastic", [.056, .043, .044], .43),
             "termination": ("metal", [.91, .56, .16], .28)}


def solids():
    import cadquery as cq

    def layer(z, x, y, height, radius):
        return (cq.Workplane("XY", origin=(0, 0, z)).box(x, y, height, centered=(True, True, False))
                .edges("|Z").fillet(radius))

    yield "ceramic", layer(.025, 3.2, 2.5, .525, .073).val()
    yield "termination", layer(.55, 3.13, 2.43, .052, .19).val()
    yield "coating", layer(.602, 3.01, 2.31, .098, .19).edges(">Z").fillet(.046).val()
    for x in (-1, 1):
        for y in (-1, 1):
            corners = [(.70,1.21), (.74,1.25), (1.56,1.25), (1.6,1.21), (1.6,.45)]
            corners.extend([(1.10,.45), (.70,.85)] if x == y == -1 else [(.70,.45)])
            yield "termination", cq.Workplane("XY").polyline([(x*a, y*b) for a, b in corners]).close().extrude(.025).val()
