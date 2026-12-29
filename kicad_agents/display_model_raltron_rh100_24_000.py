"""Raltron RH100 Rev C, pp. 1 and 3. One possible carrier chamfer."""
PART = "electronic_crystal_3225_surface_mount_4_pin_24_mhz_8_pf_50_ohm_esr_raltron_rh100_24_000_8_1015_ext_tr_ns1"
PACKAGE = "raltron_rh100_24_000"
PAGE = 3
BOUNDS = [3.2, 2.5, .7]
MARKING = dict(policy="verified_literal", text="R24.00", physical_aspect=True,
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
            corners = [(.6, 1.18), (.67, 1.25), (1.53, 1.25), (1.6, 1.18), (1.6, .35)]
            corners.extend([(.87, .35), (.6, .55)] if x == y == 1 else [(.6, .35)])
            yield "termination", cq.Workplane("XY").polyline([(x*a, y*b) for a, b in corners]).close().extrude(.025).val()
