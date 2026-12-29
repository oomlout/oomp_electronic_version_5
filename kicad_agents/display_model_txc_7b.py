"""TXC 7B, package drawing viewed from above, pin 1 lower left."""
PART = "electronic_crystal_5032_surface_mount_4_pin_11_2896_mhz_12_pf_100_ohm_esr_txc_7b_11_2896maae_t"
PACKAGE = "txc_7b"
PAGE = 1
BOUNDS = [5., 3.2, .90]
MATERIALS = {"ceramic": ("plastic", [.039, .034, .031], .38),
             "termination": ("metal", [.82, .53, .17], .26),
             "coating": ("metal", [.63, .63, .59], .35)}


def solids():
    import cadquery as cq

    def layer(w, d, z, h, r):
        return (cq.Workplane("XY", origin=(0, 0, z)).rect(w, d)
                .extrude(h).edges("|Z").fillet(r))

    base = layer(5., 3.2, .035, .465, .055)
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        x, y = 2.5 * sx, 1.6 * sy
        pad = cq.Workplane("XY", origin=(1.9 * sx, 1.15 * sy, 0)).rect(1.2, .9).extrude(.035)
        if sx == -1 and sy == 1:
            clip = [(-1.63, .69), (-1.28, 1.04), (-1.28, .69)]
            pad = pad.cut(cq.Workplane("XY").polyline(clip).close().extrude(.05))
        bore = cq.Workplane("XY", origin=(x, y, 0)).circle(.13).extrude(.50)
        trim = cq.Workplane("XY", origin=(x, y, 0)).circle(.17).extrude(.50)
        quadrant = cq.Workplane("XY").rect(5., 3.2).extrude(.50)
        yield "termination", pad.union(trim.intersect(quadrant)).cut(bore).val()
        base = base.cut(trim)
    yield "ceramic", base.val()
    yield "termination", layer(4.98, 3.18, .50, .082, .19).val()
    yield "coating", layer(4.8, 2.99, .582, .318, .23).edges(">Z").fillet(.07).val()
