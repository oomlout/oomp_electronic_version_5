"""Horizontal Omega PCC-SMP-K. Mating face at -Y. Dimensions from sheet p. 2."""
PART = "electronic_connector_thermocouple_miniature_type_k_through_hole_horizontal_omega_pcc_smp_k_5"
PACKAGE = "omega_pcc_smp_k_5"
PAGE = 2
BOUNDS = [16.248, 20.8, 10.6]
MATERIALS = {
    "resin": ("plastic", [.78, .76, .71], .42),
    "termination": ("metal", [.79, .44, .24], .34),
    "legend": ("plastic", [.032, .028, .025], .48),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, -3.05, 4.3, 15.5, 14.7, 6.3).edges("|Y").fillet(.28)
    # Unequal miniature blade apertures, deeper recess on the negative side.
    for side, letter, slot in ((-1, "K", 3.95), (1, "+", 2.85)):
        x = 3.95 * side
        body = body.cut(box(x, -10.17, 4.8, 6.85, .56, 5.3))
        body = body.cut(box(x, -4.4, 5.9, slot, 11.3, 1.5))
        yield "termination", box(x, -4, 5.9, slot-.25, 10, .22).val()
        # Invariant face legends only. Leave out the wordmark.
        ink = cq.Workplane("XY", origin=(x, -8.35, 10.58))

        glyph = ink.text(letter, 2.8, .02, font="Arial", combine=False)
        body = body.cut(glyph)
        yield "legend", glyph.val()
        tag = box(x, 7.35, 8.22, 4.8, 6.1, .38)
        tag = tag.union(box(side*5.15, 7.9, 4.7, 4.8, 4.9, .38))
        tag = tag.union(box(side*7.05, 7.9, 4.7, .36, 4.9, 3.9))
        tag = tag.union(box(side*6.858, 7.9, 0, .36, 1.6, 4.82))
        yield "termination", tag.val()
    strap = box(0, -5.562, 10.22, 16.248, 1.6, .38)
    for side in (-1, 1):
        strap = strap.union(box(side*7.874, -5.562, 1.5, .5, 1.6, 9.1))
    strap = strap.edges("|Y and >Z").fillet(.28)
    yield "termination", strap.val()
    yield "resin", body.cut(strap).val()
