"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_connector_micro_usb_surface_mount_5_pin_right_angle_molex_105017_0001"
PACKAGE = "molex_105017_0001"
BOUNDS = [8, 5.4, 3.25]
PAGE = 1
MATERIALS = {
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'contact': ('metal', [0.94, 0.61, 0.185], 0.245),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    def profile(y, a):
        side = [(3.75+a, 3.05+a), (3.75+a, 1.42), (2.93+a, .6-a)]
        return (cq.Workplane("XZ", origin=(0, y, 0))
                .polyline(side + [(-x, z) for x, z in reversed(side)]).close())

    def lip(offset):
        return cq.Solid.makeLoft([profile(y, a+offset).val() for y, a in
                                 [(-2.85, 0), (-3.25, .2)]], True)

    shell = profile(2.15, 0).extrude(5).edges("|Y").fillet(.33)
    shell = shell.cut(profile(2.3, -.3).extrude(5.3).edges("|Y").fillet(.13))
    yield "termination", lip(0).cut(lip(-.26))
    for s in (-1, 1):
        x = s*2.375
        shell = shell.cut(box(x, -.96, 2.6, .8, 1.56, .9).edges("|Z").fillet(.23))
        shell = shell.cut(box(x, -.56, 2.64, 1.1, .33, .9))
        yield "termination", box(x, -1.6, 2.88, .69, .36, .34).edges("|X").fillet(.08).val()
        yield "termination", box(3.50*s, -1.1, 0, .3, .9, 1.77).edges('|X').fillet(.14).val()
        yield "termination", box(3.75*s, -1.1, 1.47, .50, .9, .62).edges('|Y').fillet(.18).val()
        yield "termination", box(2.5*s, 1.6, 0, .6, .3, 2.48).edges('|Y').fillet(.12).val()
    yield "termination", shell.cut(box(0, 1.63, .5, 4.2, 1.3, .49)).val()
    yield "coating", box(0, 1.28, .93, 6.18, 1.48, 1.82).edges('|Y').fillet(.21).val()
    yield "coating", box(0, -.96, 1.99, 3.45, 3.6, .48).edges('|Z').fillet(.12).val()
    for x in (-1.3, -.65, 0, .65, 1.3):
        yield "contact", box(x, -1, 1.86, .25, 3.28, .13).val()
        yield "contact", box(x, 1.94, .60, .25, .42, .69).edges('|X').fillet(.1).val()
