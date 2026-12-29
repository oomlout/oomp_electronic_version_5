"""Drawing-based display of yxc_x201616mob4si from p. 1. Seal relief is illustrative."""
PART = "electronic_crystal_2016_surface_mount_4_pin_16_mhz_12_pf_100_ohm_esr_yxc_crystal_oscillators_x201616mob4si"
PACKAGE = "yxc_x201616mob4si"
PAGE = 1
BOUNDS = [2, 1.6, 0.45]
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
    a, b = u+0.65, v+0.55
    for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)), 1):
        profile = [(a, v), (a, b-.055), (a-.055, b), (u, b)]
        profile.extend([(u, v+.17), (u+.17, v)] if i == 4 else [(u, v)])
        yield "termination", cq.Workplane("XY").polyline([(x*r, y*s) for r, s in profile]).close().extrude(.02).val()
