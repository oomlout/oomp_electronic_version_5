"""Pulse W3011 v1.1 pp. 1-2. Silver electrodes, two terminals on three lands."""
PART = "electronic_antenna_chip_3_2_mm_x_1_6_mm_1_575_ghz_pulse_electronics_w3011"
PACKAGE = "pulse_w3011"
PAGE = 1
BOUNDS = [3.2, 1.6, 1.1]
MATERIALS = {"ceramic": ("plastic", [.224, .076, .029], .49),
             "termination": ("metal", [.80, .78, .74], .36)}


def solids():
    import cadquery as cq

    def box(x, z, w, d, h):
        return cq.Workplane("XY", origin=(x, 0, z)).box(w, d, h, centered=(True, True, False))

    yield "ceramic", box(0, .018, 3.164, 1.6, 1.064).edges().fillet(.072).val()
    for sign in (-1, 1):
        yield "termination", box(sign*1.29, 0, .62, 1.36, .018).edges("|Z").fillet(.023).val()
        yield "termination", box(sign*1.591, .015, .018, 1.36, 1.07).val()
        edge = [(sign*x, sign*y) for x, y in ((-1.6, -.68), (-.925, -.68), (.62, .68), (-1.6, .68))]
        yield "termination", cq.Workplane("XY", origin=(0, 0, 1.082)).polyline(edge).close().extrude(.018).val()
