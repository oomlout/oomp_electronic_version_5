"""RC01812, looking into the latch-up opening from -Y. Board surface at Z 4.2."""
PART = "electronic_connector_rj45_8p8c_surface_mount_recessed_shielded_dual_led_rch_rc01812"
PACKAGE = "rch_rc01812"
PAGE = 1
BOUNDS = [16.2, 16.8, 11.1]
MATERIALS = {
    "housing": ("plastic", [.012, .012, .016], .36),
    "termination": ("metal", [.68, .66, .64], .27),
    "contact": ("metal", [.84, .58, .22], .28),
    "green": ("plastic", [.06, .38, .09], .23),
    "yellow": ("plastic", [.77, .53, .04], .23),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Narrow insert below board level, retained by a folded plated shell.
    body = box(0, -.9, 4.55, 15.76, 14.9, 6.33)
    body = body.union(box(0, -2.6, .2, 13.7, 11.5, 4.4))
    body = body.union(box(0, -7.05, .21, 15.76, 2.60, 4.45))
    shell = box(0, -.8, 0, 16.2, 15.2, 11.1).edges("|Y").fillet(.18)
    shell = shell.cut(box(0, -.8, .2, 15.8, 16, 10.7))
    shell = shell.cut(box(0, 2.0, -.1, 17, 15.6, 4.4))
    for s, colour in [(-1, "yellow"), (1, "green")]:
        tab = box(s*8, -.45, 1.82, .2, 1.88, 3.4).edges("|X and <Z").fillet(.8)
        shell = shell.union(tab)
        lens = box(s*5.71, -8, 8.92, 3.12, .8, 1.38).edges("|Y").fillet(.14)
        body = body.cut(lens)
        yield colour, lens.val()
    # Recess for latch at top of the port.
    notch = box(0, -6.5, 9.55, 6.1, 4.1, 1.7)
    body = body.cut(box(0, -2.25, 1.55, 12.2, 12.8, 6.9))
    body = body.cut(box(0, -2.25, 8.4, 6.1, 12.8, 1.8)).cut(notch)
    yield "termination", shell.cut(notch).val()
    for i in range(8):
        x = (i-3.5)*1.02
        wire = (cq.Workplane("YZ", origin=(x-.2, 0, 0))
                .polyline([(-7.2, 1.55), (4.15, 3.16), (4.15, 3.38), (-7.2, 1.77)])
                .close().extrude(.4))
        yield "contact", wire.val()
        pin = box(x, 6.25, 4.2, .4, 4.3, .22)
        pin = pin.union(box(x, 4.26, 3.16, .4, .22, 1.24))
        body = body.cut(pin)
        yield "termination", pin.val()
    yield "housing", body.val()
    for x in (-7.06, -4.77, 4.77, 7.06):
        yield "termination", box(x, 6.1, 4.2, .5, 3.0, .35).val()
