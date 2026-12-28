"""Approximate display model from SparkFun photos and Eagle silk. No PCB approval."""
PART = "electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_3_pin_socket_right_angle_sparkfun_prt_26992"
MPN = "PRT-26992"
PACKAGE = "sparkfun_prt_26992"
BOUNDS = [7.87, 11.90, 2.54]
MATERIALS = {"body": ("plastic", [.014, .012, .011], .41),
             "termination": ("metal", [.61, .40, .18], .36)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    body = box(0, -1.70, 1.32, 7.87, 8.50, 2.44).edges().fillet(.075)
    for x in (-2.54, 0, 2.54):
        mouth = (cq.Workplane("XZ", origin=(x, -5.51, 1.32)).rect(.96, .96)
                 .workplane(offset=.48).rect(1.77, 1.77).loft())
        body = body.cut(mouth).cut(box(x, -1.7, 1.32, .96, 8.55, .96))
        profile = [(-4.6, 1.02), (2.85, 1.02), (4.05, 0), (5.95, 0),
                   (5.95, .2), (4.13, .2), (2.93, 1.22), (-4.6, 1.22)]
        yield "termination", (cq.Workplane("YZ", origin=(x-.32, 0, 0))
                              .polyline(profile).close().extrude(.64).edges("|X").fillet(.055).val())
        yield "termination", box(x, -.95, 1.67, .65, 7.0, .18).val()
    yield "body", body.val()
