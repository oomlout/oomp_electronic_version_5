"""SHOU HAN TS3625A external envelope and two formed contacts, page 1."""
PART = "electronic_switch_tactile_surface_mount_shou_han_ts3625a"
PACKAGE = "shou_han_ts3625a"
PAGE = 1
BOUNDS = [8., 3.7, 2.5]
MATERIALS = {
    "coating": ("plastic", [.025, .023, .027], .44),
    "button": ("plastic", [.80, .76, .60], .40),
    "termination": ("metal", [.71, .70, .66], .27),
    "cover": ("metal", [.54, .53, .51], .33),
}


def solids():
    import cadquery as cq

    def slab(w, d, z, h, r):
        return (cq.Workplane("XY", origin=(0, 0, z)).box(w, d, h, centered=(True, True, False))
                .edges("|Z").fillet(r))

    case = slab(6.05, 3.70, 0, 1.22, .13)
    case = case.cut(slab(1.38, 4, -.1, .46, .14))
    yield "coating", case.val()
    cap = slab(5.98, 3.66, 1.22, .10, .12)
    collar = (cq.Workplane("XY", origin=(0, 0, 1.32)).rect(4.50, 2.70)
              .workplane(offset=.48).rect(3.96, 2.12).loft().edges(">Z").fillet(.09))
    cap = cap.union(collar).cut(slab(2.82, 1.47, 1.17, .82, .11))
    for s in (-1, 1):
        for t in (-1, 1):
            notch = slab(.65, .46, 1.15, .26, .18).translate((s*2.99, t*.70, 0))
            cap = cap.cut(notch)
            yield "cover", slab(.10, .66, .52, .74, .04).translate((s*2.975, t*1.39, 0)).val()
        path = [(2.9, .32), (3.23, .32), (3.46, 0), (4, 0),
                (4, .2), (3.56, .2), (3.33, .52), (2.9, .52)]
        leg = cq.Workplane("XZ", origin=(0, .3, 0)).polyline([(s*x, z) for x, z in path])
        yield "termination", leg.close().extrude(.6).val()
    yield "cover", cap.val()
    yield "button", slab(2.65, 1.3, 1.22, 1.28, .10).edges(">Z").fillet(.06).val()
