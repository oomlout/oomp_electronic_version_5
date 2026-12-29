"""Hirose ZX80-B-5SA(30), EDC-126145-30-00 p1. Seating plane at Z=0."""
PART = "electronic_connector_micro_usb_surface_mount_5_pin_vertical_plug_hirose_zx80_b_5sa_30"
PACKAGE = "zx80_b_5sa_30"
BOUNDS = [20.55, 6.30, 14.15]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.013, .012, .015], .40),
             "termination": ("metal", [.72, .70, .67], .28),
             "contact": ("metal", [.93, .58, .19], .24)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    # The screw cutouts open outwards. Axis of the mating shell is (0, 0).
    base = box(0, .37, .60, 20.55, 6.30, 1.20)
    for sign in (-1, 1):
        cut = cq.Workplane("XY", origin=(8.275 * sign, .37, -.2)).circle(1.6).extrude(1.6)
        base = base.cut(cut).cut(box(9.5 * sign, .37, .6, 2.45, 3.2, 1.6))
    base = base.cut(box(0, -2.2, .6, 5.9, 2.55, 1.6))
    yield "coating", base.edges("|Z").fillet(.18).val()
    yield "coating", box(0, .22, 4.15, 8.55, 4.20, 5.9).edges("|Z").fillet(.22).val()
    for sign in (-1, 1):
        for y, span in ((1.29, .7), (-1.86, 1.0)):
            tab = box(sign * 3.325, y, -.575, .2, span, 1.15)
            yield "termination", tab.edges("|X and <Z").fillet(.12).val()
        yield "termination", box(sign * 3.325, .05, 4.18, .2, 4.08, 5.95).val()
        for y in (-1.2, 1.94):
            yield "coating", box(sign * 4.45, y, 1.85, .4, 1.04, 1.30).val()

    def profile(inset, z, h):
        w, r = 3.41 - inset, .92 - inset
        pts = [(-w, -r), (w, -r), (w, .12), (w - .8, r),
               (-w + .8, r), (-w, .12)]
        return cq.Workplane("XY", origin=(0, 0, z)).polyline(pts).close().extrude(h)

    shell = profile(0, 7.1, 5.9).edges("|Z").fillet(.16).cut(profile(.17, 7., 6.2))
    for x in (-1.65, 1.65):
        shell = shell.cut(box(x, -.88, 10.95, .86, .55, 2.65))
        yield "termination", box(x, -.85, 10.95, .61, .15, 2.65).val()
    yield "termination", shell.val()
    yield "coating", box(0, -.46, 10, 5.95, .58, 5.8).edges("|Z").fillet(.1).val()
    for x in (-1.3, -.65, 0, .65, 1.3):
        yield "termination", box(x, -1.74, .08, .15, 1.36, .16).val()
        yield "termination", box(x, -1.12, .68, .15, .15, 1.18).val()
        yield "contact", box(x, -.10, 10.03, .22, .14, 5.65).val()
