"""Sullins SBH11 SM. Key at -Y. Housing proportions from the Pi Wedge and SBH11 family."""
PART = "electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_shrouded_sullins_sbh11_nbpc_d20_sm_bk"
PACKAGE = "sullins_sbh11_nbpc_d20_sm_bk"
PAGE = 1
BOUNDS = [58.30, 10.30, 10.62]
MATERIALS = {
    "resin": ("plastic", [.017, .016, .018], .38),
    "termination": ("metal", [.93, .63, .21], .27),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    shell = box(0, 0, 1.52, 58.30, 8.8, 9.10).edges("|Z").fillet(.16)
    shell = shell.cut(box(0, 0, 4.22, 56.10, 6.50, 7))
    shell = shell.cut(box(0, -3.95, 4.22, 4.40, 1.8, 7))
    shell = shell.edges(">Z").chamfer(.12)
    # Pin-one triangle moulded into the front wall.
    triangle = (cq.Workplane("XZ", origin=(-24.13, -4.25, 9.35))
                .polyline([(-1.05, 0), (0, -1.88), (1.05, 0)]).close().extrude(.30))
    shell = shell.cut(triangle)
    for side in (-1, 1):
        shell = shell.cut(box(side*28.62, 0, 1.4, 1.4, 2.90, 6.1))
        for x in (-27.2, 0, 27.2):
            if x or side == 1:
                shell = shell.union(box(x, 4.4*side, 1.52, .55, .30, 8.9).edges("|Z").fillet(.12))
    # Bend radii and tine chamfers illustrate the SM contact form.
    for column in range(20):
        x = (column - 9.5) * 2.54
        for side in (-1, 1):
            y = 1.27 * side
            shell = shell.cut(box(x, y, 1.50, .66, .66, 2.8))
            post = box(x, y, 0, .64, .64, 10.22).edges(">Z").chamfer(.16)
            toe = box(x, side*3.05, 0, .64, 4.20, .64)
            contact = post.union(toe).edges("|X and <Z").fillet(.20)
            yield "termination", contact.val()
    yield "resin", shell.val()
