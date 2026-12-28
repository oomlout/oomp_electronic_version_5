"""WR-FPC 686106188622. FFC enters from -Y, contacts upper face."""
PART = "electronic_connector_fpc_1_mm_pitch_surface_mount_6_pin_right_angle_top_contact_lif_wurth_elektronik_686106188622"
PACKAGE = "wr_fpc_lif_6"
PAGE = 1
BOUNDS = [12.30, 6.80, 3.10]
MATERIALS = {"ceramic": ("plastic", [.85, .80, .65], .38),
             "termination": ("metal", [.64, .62, .59], .33)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, -1., 0, 9.8, 4.8, 3.1).edges("|X").fillet(.10)
    body = body.cut(box(0, -1.58, .66, 7.05, 3.94, .89))
    for i in range(6):
        x = i - 2.5
        body = body.cut(box(x, -1.59, 1.48, .44, 3.87, 1.14))
        beam = [(-3.21, 1.16), (-2.89, .96), (-2.27, 1.02), (-1.26, 1.96),
                (.29, 1.96), (.29, 2.16), (-1.32, 2.16), (-2.35, 1.22),
                (-2.86, 1.16), (-3.14, 1.35)]
        yield "termination", cq.Workplane("YZ", origin=(x-.175, 0, 0)).polyline(beam).close().extrude(.35).val()
        tail = box(x, 2.4, 0, .35, 2., .20).union(box(x, 1.5, .20, .35, .2, .88))
        yield "termination", tail.edges("|X and <Z").fillet(.055).val()
    for sign in (-1, 1):
        ear = box(sign*5.525, .4, 0, 1.25, 2., .2)
        yield "termination", ear.cut(box(sign*6.08, .4, -.02, .72, .55, .26)).val()
    yield "ceramic", body.val()
