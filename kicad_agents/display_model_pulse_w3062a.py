"""Pulse W3062A pp. 1–2. The stepped top pattern is illustrative only."""
PART = "electronic_antenna_chip_7_mm_x_1_56_mm_1_575_ghz_pulse_electronics_w3062a"
PACKAGE = "pulse_w3062a"
PAGE = 1
BOUNDS = [7., 1.56, 1.6]
MATERIALS = {"ceramic": ("plastic", [.39, .34, .30], .53),
             "termination": ("metal", [.81, .78, .74], .34)}


def solids():
    import cadquery as cq

    def box(x, z, w, d, h):
        return cq.Workplane("XY", origin=(x, 0, z)).box(w, d, h, centered=(True, True, False))

    yield "ceramic", box(0, .018, 6.964, 1.56, 1.564).edges().fillet(.031).val()
    for sign in (-1, 1):
        yield "termination", box(sign*3, 0, 1., 1.36, .018).edges("|Z").fillet(.027).val()
        yield "termination", box(sign*3.491, .018, .018, 1.36, 1.564).val()
        edge = [(sign*x, sign*y) for x, y in ((-3.5, -.68), (.78, -.68),
                (.78, -.117), (-1., -.117), (-1., .68), (-3.5, .68))]
        yield "termination", cq.Workplane("XY", origin=(0, 0, 1.582)).polyline(edge).close().extrude(.018).val()
