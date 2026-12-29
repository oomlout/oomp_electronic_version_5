"""Kailh PG1350 socket. Outer face per CPG135001S30 p. 1."""
PART = "electronic_connector_keyboard_choc_surface_mount_2_pin_hot_swap_socket_kailh_cpg135001s30"
PACKAGE = "kailh_cpg135001s30"
PAGE = 1
BOUNDS = [13.15, 6.85, 3.05]
MARKING = dict(policy="verified_literal", text="Kailh", physical_aspect=True,
               maximum_width_mm=2.34, maximum_height_mm=.88,
               rotation_degrees=90, offset_y_mm=.32)
MATERIALS = {"coating": ("plastic", [.019, .019, .024], .42),
             "termination": ("metal", [.65, .62, .59], .28),
             "pin_indicator": ("metal", [.78, .54, .17], .27)}
INK = ("plastic", [.058, .052, .064], .40)


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, 1.25)).moveTo(-4.775, .48)
            .lineTo(-4.025, 1.225).lineTo(-2.05, 1.225)
            .threePointArc((-.9, 1.6), (0, 2.95)).lineTo(.5, 3.425)
            .lineTo(4.775, 3.425).lineTo(4.775, -.68)
            .lineTo(4.21, -1.225).lineTo(1.18, -1.225)
            .threePointArc((.38, -1.56), (0, -2.42))
            .lineTo(0, -2.67).lineTo(-.755, -3.425).lineTo(-4.025, -3.425)
            .lineTo(-4.775, -2.675).close().extrude(1.8))
    for s in (-1, 1):
        x, y = s*2.5, s*1.1
        hole = cq.Workplane("XY", origin=(x, y, -.1)).rect(1.74, 1.10).extrude(3.5)
        ring = cq.Workplane("XY", origin=(x, y, 0)).circle(1.45).extrude(1.25)
        yield "coating", ring.edges("<Z").chamfer(.14).cut(hole).val()
        cut = cq.Workplane("XY").box(4.10, 2.14, 1.75).translate((s*3.71, y, 2.62))
        body = body.cut(hole).cut(cut)
        profile = [(s*u, z) for u, z in [(2.94, 2.82), (4.91, 2.82), (4.91, 1.26),
                   (6.575, 1.26), (6.575, 1.46), (5.11, 1.46), (5.11, 3.02), (2.94, 3.02)]]
        leg = cq.Workplane("XZ", origin=(0, y+.84, 0)).polyline(profile).close().extrude(1.68)
        yield "termination", leg.edges("|Y").fillet(.065).val()
        for side in (-1, 1):
            leaf = [(y+side*d, z) for d, z in [(.44, .49), (.17, 1.03), (.37, 2.61),
                                               (.75, 2.89), (.82, 2.78), (.48, 2.53),
                                               (.30, 1.05), (.54, .56)]]
            spring = cq.Workplane("YZ", origin=(x-.6, 0, 0)).polyline(leaf).close().extrude(1.20)
            yield "pin_indicator", spring.edges("|X").fillet(.025).val()
    yield "coating", body.edges(">Z").fillet(.047).val()
