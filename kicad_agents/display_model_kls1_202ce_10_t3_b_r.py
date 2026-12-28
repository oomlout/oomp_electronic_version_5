"""KLS1-202CE T3, page 3. Top view with key at negative Y, aligned to the SWD guide."""
PART = "electronic_connector_header_1_27_mm_pitch_surface_mount_dual_row_10_pin_shrouded_with_posts_kls_kls1_202ce_10_t3_b_r"
PACKAGE = "kls1_202ce_10_t3_b_r"
PAGE = 3
BOUNDS = [12.55, 5.50, 6.50]
MATERIALS = {
    "resin": ("plastic", [.016, .015, .018], .39),
    "termination": ("metal", [.93, .63, .21], .26),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Z=0 at the board. The 5.50 mm moulding sits 0.20 mm above it.
    shell = box(0, 0, .20, 12.55, 5., 5.50).edges("|Z").fillet(.16)
    pocket = box(0, 0, 2.20, 11.25, 3.60, 3.7)
    shell = shell.cut(pocket).cut(box(0, -2.22, 2.20, 2.30, 1.10, 3.7))
    shell = shell.edges(">Z").chamfer(.09)
    # Post length is measured from the bottom of the housing.
    for x in (-1.905, 1.905):
        peg = cq.Workplane("XY", origin=(x, 0, -.80)).circle(.40).extrude(1.)
        yield "resin", peg.edges("<Z").fillet(.22).val()
    for column in range(-2, 3):
        x = 1.27 * column
        for sign in (-1, 1):
            y = sign * .635
            shell = shell.cut(box(x, y, .19, .41, .41, 2.05))
            # The 3.00 mm posts stand proud of the well floor. Toe bends are illustrative.
            tip = box(x, y, .20, .40, .40, 5.).edges(">Z").chamfer(.085)
            toe = box(x, sign * 1.5925, 0, .40, 2.315, .20).edges("|Z").fillet(.035)
            yield "termination", tip.union(toe).val()
    yield "resin", shell.val()
