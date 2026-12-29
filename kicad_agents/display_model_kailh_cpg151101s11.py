"""Kailh CPG151101S11 outer face with the wordmark upright, mm."""
PART = "electronic_connector_keyboard_mx_compatible_surface_mount_2_pin_hot_swap_socket_kailh_cpg151101s11"
PACKAGE = "kailh_cpg151101s11"
PAGE = 1
BOUNDS = [14.50, 5.89, 3.05]
MARKING = dict(policy="verified_literal", text="Kailh", physical_aspect=True,
               maximum_width_mm=2.34, maximum_height_mm=.88,
               rotation_degrees=0, offset_x_mm=3.57, offset_y_mm=1.47)
MATERIALS = {"coating": ("plastic", [.019, .019, .024], .42),
             "termination": ("metal", [.65, .62, .59], .28),
             "pin_indicator": ("metal", [.78, .54, .17], .27)}
INK = ("plastic", [.039, .038, .047], .40)


def solids():
    import cadquery as cq

    # Contour follows the narrow arm and rounded shoulder in the face view.
    body = (cq.Workplane("XY", origin=(0, 0, 1.25)).moveTo(-5.45, 2.945)
            .lineTo(3.45, 2.945).radiusArc((5.45, .945), 2.0)
            .lineTo(5.45, -2.945).lineTo(2.28, -2.945)
            .spline([(1.90, -2.81), (1.65, -2.42), (.86, -1.40), (-.53, -1.055)],
                    tangents=[(-1, 0), (-1, 0)], includeCurrent=True)
            .lineTo(-5.06, -1.055).radiusArc((-5.45, -.665), .39)
            .close().extrude(1.80))
    for s in (-1, 1):
        x, y = s*3.175, -s*1.27
        hole = cq.Workplane("XY", origin=(x, y, -.1)).rect(1.74, 1.10).extrude(3.5)
        ring = cq.Workplane("XY", origin=(x, y, 0)).circle(1.45).extrude(1.25)
        yield "coating", ring.edges("<Z").chamfer(.14).cut(hole).val()
        cut = cq.Workplane("XY").box(4.10, 2.14, 1.75).translate((s*4.42, y, 2.62))
        body = body.cut(hole).cut(cut)
        # Return bend from the pin cavity down to the PCB face.
        profile = [(s*u, z) for u, z in [(3.62, 2.82), (5.58, 2.82), (5.58, 1.26),
                    (7.25, 1.26), (7.25, 1.46), (5.78, 1.46), (5.78, 3.02), (3.62, 3.02)]]
        leg = cq.Workplane("XZ", origin=(0, y+.84, 0)).polyline(profile).close().extrude(1.68)
        yield "termination", leg.edges("|Y").fillet(.065).val()
        for side in (-1, 1):
            leaf = [(y+side*d, z) for d, z in [(.44, .49), (.17, 1.03), (.37, 2.61),
                                               (.75, 2.89), (.82, 2.78), (.48, 2.53),
                                               (.30, 1.05), (.54, .56)]]
            spring = cq.Workplane("YZ", origin=(x-.6, 0, 0)).polyline(leaf).close().extrude(1.20)
            yield "pin_indicator", spring.edges("|X").fillet(.025).val()
    yield "coating", body.edges(">Z").fillet(.047).val()
