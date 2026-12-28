"""Everlight 45-21, unpowered top view, clipped cathode corner lower right."""
PART = "electronic_led_3020_white_3800_to_4500_kelvin_everlight_45_21_lk2c_b38452c4cb2_2t"
PACKAGE = "everlight_45_21"
BOUNDS = [3., 2., 1.3]
PAGE = 11
MATERIALS = {"ceramic": ("plastic", [.84, .82, .75], .37),
             "termination": ("metal", [.77, .75, .69], .29),
             "phosphor": ("plastic", [.92, .66, .105], .43),
             "lens": ("lens", [.99, .91, .66], .15)}


def solids():
    import cadquery as cq

    def slab(z, w, d, h):
        return cq.Workplane("XY", origin=(0, 0, z)).box(w, d, h, centered=(True, True, False))

    case = slab(.18, 2.70, 2, 1.12)
    key = cq.Workplane("XY", origin=(0, 0, 1.18)).polyline(
        [(1.02, -1.05), (1.45, -1.05), (1.45, -.62)]).close().extrude(.15)
    cavity = slab(.93, 2.38, 1.72, .42).edges("|Z").fillet(.38)
    yield "ceramic", case.cut(cavity).cut(key).edges("|Z").fillet(.018).val()
    yield "phosphor", slab(.93, 2.38, 1.72, .22).edges("|Z").fillet(.38).val()
    yield "lens", slab(1.15, 2.38, 1.72, .143).edges("|Z").fillet(.38).edges(">Z").fillet(.045).val()
    for side in (1, -1):
        foot = [(side*x, z) for x, z in ((.77, 0), (1.50, 0), (1.50, .73),
                                         (1.35, .73), (1.35, .18), (.77, .18))]
        clip = cq.Workplane("XZ", origin=(0, .7, 0)).polyline(foot).close().extrude(1.4)
        yield "termination", clip.edges("|Y").fillet(.065).cut(slab(.63, 3.2, .54, .25)).val()
