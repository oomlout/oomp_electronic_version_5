"""FCI 62684-502100ALF. Closed top contact ZIF from 62684 sheet 7."""
PART = "electronic_connector_fpc_0_5_mm_pitch_surface_mount_50_pin_right_angle_top_contact_stuffer_amphenol_fci_62684_502100alf"
PACKAGE = "fci_62684_50"
BOUNDS = [30.50, 5.60, 2.00]
PAGE = 7
MATERIALS = {
    "resin": ("plastic", [.83, .77, .66], .41),
    "stuffer": ("plastic", [.71, .65, .52], .36),
    "termination": ("metal", [.93, .66, .28], .28),
    "anchor": ("metal", [.64, .63, .58], .29),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Housing depth 5 closed. The 0.60 tails project behind the housing.
    body = box(0, .20, .09, 29.30, 4.00, 1.91).edges().fillet(.04)
    body = body.cut(box(0, -.42, .33, 25.65, 3.60, 1.36))
    yield "resin", body.val()
    yield "stuffer", box(0, -2.30, .13, 30.5, 1, .53).edges().fillet(.05).val()
    yield "stuffer", box(0, -2.30, 1.16, 30.5, 1, .76).edges().fillet(.05).val()
    for side in (-1, 1):
        yield "stuffer", box(side*14.05, -2.30, .66, 2.4, 1, .5).val()
        yield "anchor", box(side*14.35, -.24, 0, 1.6, 1.66, .09).val()
        yield "anchor", box(side*14.82, -.40, .09, .22, .98, 1.15).val()
        yield "anchor", box(side*14.93, -.40, 1.24, .53, .98, .13).val()
    for i in range(50):
        x = (i - 24.5)*.5
        yield "termination", box(x, 2.31, 0, .2, .98, .09).edges("|X").fillet(.025).val()
        yield "termination", box(x, 2.26, .09, .2, .14, 1.35).val()
        yield "termination", box(x, -.15, 1.1, .2, 3.06, .37).edges("|X").fillet(.08).val()
