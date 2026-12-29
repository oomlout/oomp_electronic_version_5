"""Fedy FD-115TRGB-A2, p1. View from lens side. Pin 4 by chamfer."""
PART = "electronic_led_5_mm_rgb_common_anode_piranha_diffused_fedy_fd_115trgb_a2"
PACKAGE = "fd_115trgb_a2"
PAGE = 1
BOUNDS = [7.6, 7.6, 10.3]
MATERIALS = {"ceramic": ("lens", [.68, .69, .68], .16),
             "coating": ("lens", [.86, .85, .80], .28),
             "termination": ("metal", [.68, .68, .66], .31)}


def solids():
    import cadquery as cq

    def rim(b):
        return [(-b, -b+1.02), (-b+1.02, -b), (b, -b), (b, b), (-b, b)]

    block = (cq.Workplane("XY").polyline(rim(3.80)).close()
             .workplane(offset=2.50).polyline(rim(3.66)).close().loft()
             .edges(">Z").fillet(.075))
    for y in (-3.77, 3.77):
        block = block.cut(cq.Workplane("XY").center(0, y).circle(.55).extrude(.54))
    yield "ceramic", block.val()
    yield "coating", cq.Solid.makeSphere(2.5, (0, 0, 2.50), angleDegrees1=0, angleDegrees2=90)
    for x in (-2.54, 2.54):
        for y in (-2.54, 2.54):
            side = [(.38, 1.35), (.38, -1.65), (.65, -1.65), (.65, -2.12),
                    (.38, -2.12), (.38, -4.45), (.23, -4.73), (.23, -5.3)]
            edge = side + [(-u, v) for u, v in reversed(side)]
            pin = (cq.Workplane("XZ", origin=(x, y+.18, 0)).polyline(edge)
                   .close().extrude(.36).edges("|Y").fillet(.045))
            tab = (cq.Workplane("XY", origin=(x, y, 1.35)).rect(1.26, 1.52)
                   .extrude(.31).edges("|Z").fillet(.21))
            if x > 0:
                tab = tab.faces(">Z").workplane().hole(.4)
            yield "termination", pin.union(tab).val()
