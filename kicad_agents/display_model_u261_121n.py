"""XKB X-U261-121N-4BS2S A1. Stake midpoint at origin, mouth faces -Y."""
PART = "electronic_connector_usb_c_surface_mount_12_pin_right_angle_plug_xkb_connection_u261_121n_4bs2s"
PACKAGE = "u261_121n_4bs2s"
BOUNDS = [8.75, 13.61, 3.50]
PAGE = 1
MATERIALS = {"termination": ("metal", [.65, .65, .65], .26),
             "ceramic": ("plastic", [.022, .020, .018], .30),
             "pin_indicator": ("metal", [.85, .54, .15], .26)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    sleeve = box(0, -7.185, .95, 8.25, 11.25, 2.4).edges("|Y").fillet(1.18)
    void = box(0, -7.185, .95, 7.85, 11.6, 2.0).edges("|Y").fillet(.98)
    shell = sleeve.cut(void)
    for side in (-1, 1):
        x = side * 2.
        shell = shell.cut(box(x, -3.68, .95, 1.24, 1.38, 3).edges("|Z").fillet(.12))
        for z in (-.14, 2.04):
            yield "termination", box(x, -3.43, z, .95, .81, .2).edges("|Z").fillet(.07).val()
        yield "termination", box(x, -1.99, 2.19, .48, 1.47, .12).edges("|Z").fillet(.20).val()
        tab = box(side*4.275, 0, .50, .20, 1.5, 2.9).edges("|X and <Z").fillet(.33)
        tab = tab.cut(box(side*4.275, 0, .03, .6, .62, .62).edges("|X").fillet(.15))
        yield "termination", tab.union(box(side*3.74, -.47, 2.03, 1.27, 2.44, .24)).val()
        yield "termination", box(side*3.56, -.63, .14, .43, .88, .28).val()
    yield "termination", shell.cut(box(0, -3.08, 2.1, .94, 2.03, .52)).val()
    spring = [(-2.08, 1.93), (-2.08, 2.12), (-3.91, 2.55), (-3.91, 2.36)]
    yield "termination", cq.Workplane("YZ", origin=(-.39, 0, 0)).polyline(spring).close().extrude(.78).val()
    insert = box(0, -6.35, .95, 7.85, 12.31, 2.).edges("|Y").fillet(.985)
    yield "ceramic", insert.cut(box(0, -10.38, .95, 6.83, 5.08, 1.30).edges("|Y").fillet(.63)).val()
    for sign, positions in [(1, (-2.75, -.25, .25, .75, 1.25, 1.75, 2.25, 2.75)),
                            (-1, (-2.75, -2.25, -1.75, -1.25))]:
        for x in positions:
            yield "pin_indicator", box(x, -9.94, .95+sign*.55, .23, 4.4, .2).edges("|X").fillet(.08).val()
    for i in range(12):
        x = -.5*5.5 + .5*i
        yield "termination", box(x, .16, .08, .26, 1.28, .16).union(box(x, -.15, .32, .26, .24, .64)).val()
