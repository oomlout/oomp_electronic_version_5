"""Drawing-based display of epson_fa_20h_40 from p. 1. Seal relief is illustrative."""
PART = "electronic_crystal_2520_surface_mount_4_pin_40_mhz_10_pf_40_ohm_esr_epson_fa_20h_40_0000mf10z_k3"
PACKAGE = "epson_fa_20h_40"
PAGE = 1
BOUNDS = [2.5, 2, 0.55]
MATERIALS = {"coating": ("metal", [.68, .64, .55], .34),
             "ceramic": ("plastic", [.049, .041, .04], .43),
             "termination": ("metal", [.88, .56, .16], .29)}


def solids():
    import cadquery as cq

    def layer(z, x, y, height, radius):
        return (cq.Workplane("XY", origin=(0, 0, z)).box(x, y, height, centered=(True, True, False))
                .edges("|Z").fillet(radius))

    length, width, height = BOUNDS
    yield "ceramic", layer(.02, length, width, height-.15, .045).val()
    yield "termination", layer(height-.13, length-.06, width-.06, .042, .14).val()
    yield "coating", layer(height-.088, length-.17, width-.17, .088, .14).edges(">Z").fillet(.035).val()
    # Bottom view reflected into display coordinates with +Y up.
    u, v = 0.7/2, 0.5/2
    a, b = u+0.8, v+0.65
    for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)), 1):
        profile = [(a, v), (a, b-.055), (a-.055, b), (u, b)]
        profile.extend([(u, v+.30), (u+.30, v)] if i == 2 else [(u, v)])
        yield "termination", cq.Workplane("XY").polyline([(x*r, y*s) for r, s in profile]).close().extrude(.02).val()
