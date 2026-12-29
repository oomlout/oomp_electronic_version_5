"""Hirose FH34SRJ series, pages 2–4. Closed actuator, no cable."""
PART = "electronic_connector_fpc_0_5_mm_pitch_surface_mount_12_pin_right_angle_dual_contact_back_flip_hirose_fh34srj_12s_0_5sh_50"
PACKAGE = "fh34srj_12s_0_5sh_50"
BOUNDS = [8, 3.8, 1]
PAGE = 3
MATERIALS = {
    "resin": ("plastic", [.29, .28, .265], .39),
    "latch": ("plastic", [.027, .024, .023], .38),
    "termination": ("metal", [.88, .57, .18], .26),
    "anchor": ("metal", [.61, .59, .57], .29),
}


def solids():
    # Present the socket opening toward both cameras.
    for role, shape in _drawing_solids():
        yield role, shape.rotate((0, 0, 0), (0, 0, 1), 180)


def _drawing_solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    shell = box(0, -.16, .10, 8, 2.92, .90).edges().fillet(.035)
    shell = shell.cut(box(0, .47, .32, 6.60, 1.78, .405))
    shell = shell.cut(box(0, -1.18, .46, 7.46, 1.68, .65))
    yield "resin", shell.val()
    lever = box(0, -1.12, .46, 7.38, 1.56, .49).edges().fillet(.038)
    yield "latch", lever.val()
    for side in (-1, 1):
        yield "anchor", box(side*3.75, -.95, 0, .32, .69, .10).val()
    for i in range(12):
        x = 2.75 - i*.50
        yield "termination", box(x, 1.53, 0, .16, .74, .10).edges("|X").fillet(.023).val()
        yield "termination", box(x, 1.34, .10, .16, .215, .19).val()
        for z in (.27, .668):
            yield "termination", box(x, .56, z, .15, 1.38, .103).edges("|X").fillet(.034).val()
