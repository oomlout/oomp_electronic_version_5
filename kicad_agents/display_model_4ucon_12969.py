"""4UCON 12969 A3. Four contacts, cable enters from the viewer's side."""
PART = "electronic_connector_fpc_1_mm_pitch_surface_mount_4_pin_right_angle_dual_contact_non_zif_4ucon_12969"
PACKAGE = "4ucon_12969"
BOUNDS = [6, 6.54, 2.85]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.015, .016, .019], .40),
             "termination": ("metal", [.70, .68, .65], .27)}


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, c):
        return cq.Workplane("XY").box(a, b, c).translate((x, y, z))

    housing = box(0, 2.2, 1.425, 6, 4.4, 2.85).edges().fillet(.055)
    housing = housing.cut(box(0, 1.96, 1.43, 5.1, 4.12, .50))
    for x in (-1.5, -.5, .5, 1.5):
        housing = housing.cut(box(x, 2.2, 1.43, .30, 4.5, 1.96))
        lead = [(6.54, 0), (4.67, 0), (4.18, .53), (3.87, .53),
                (3.87, 2.21), (4.12, 2.21), (4.12, .78), (4.31, .78),
                (4.80, .25), (6.54, .25)]
        for high in (False, True):
            tine = [(.36, .76), (.53, .59), (4, .59), (4, .84),
                    (1.35, .84), (.88, 1.29), (.63, 1.22)]
            if high:
                tine = [(y, 2.86-z) for y, z in tine]
            spring = cq.Workplane("YZ", origin=(x-.125, 0, 0)).polyline(tine).close()
            yield "termination", spring.extrude(.25).edges("|X").fillet(.035).val()
        tail = cq.Workplane("YZ", origin=(x-.125, 0, 0)).polyline(lead).close()
        yield "termination", tail.extrude(.25).edges("|X").fillet(.045).val()
    yield "coating", housing.val()
