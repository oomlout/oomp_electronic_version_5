"""Drawing-based display of abracon_abs07aig_7 from p. 3. Seal relief is illustrative."""
PART = "electronic_crystal_3215_surface_mount_2_pin_32_768_khz_7_pf_80000_ohm_esr_abracon_abs07aig_32_768khz_7_t"
PACKAGE = "abracon_abs07aig_7"
PAGE = 3
BOUNDS = [3.2, 1.5, 0.9]
MATERIALS = {"coating": ("metal", [.68, .64, .55], .34),
             "ceramic": ("plastic", [.049, .041, .04], .43),
             "termination": ("metal", [.88, .56, .16], .29)}


def solids():
    import cadquery as cq

    def layer(z, x, y, height, radius):
        return (cq.Workplane("XY", origin=(0, 0, z)).box(x, y, height, centered=(True, True, False))
                .edges("|Z").fillet(radius))

    length, width, height = BOUNDS
    body = layer(.02, length, width, height-.15, .045)
    yield "ceramic", layer(height-.13, length-.06, width-.06, .042, .14).val()
    yield "coating", layer(height-.088, length-.17, width-.17, .088, .14).edges(">Z").fillet(.035).val()
    # Reflect the underside drawing about X to show it from above.
    for side in (-1, 1):
        profile = [(.85, .65), (1.53, .65), (1.60, .58), (1.60, -.58), (1.53, -.65)]
        profile.extend([(1.10, -.65), (.85, -.40)] if side < 0 else [(.85, -.65)])
        yield "termination", cq.Workplane("XY").polyline([(side*x, y) for x, y in profile]).close().extrude(.02).val()
        end = cq.Workplane("XY").box(.02, 1.1, .24).translate((side*1.59, 0, .14))
        body = body.cut(end)
        yield "termination", end.val()
    yield "ceramic", body.val()
