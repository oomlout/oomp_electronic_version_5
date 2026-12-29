"""Molex 2042830001, SD rev A p1. End notch and radiator widths estimated."""
PART = "electronic_antenna_chip_3_2_mm_x_1_6_mm_1_575_ghz_molex_2042830001"
PACKAGE = "molex_2042830001"
BOUNDS = [3.20, 1.60, 1.10]
PAGE = 1
MATERIALS = {"ceramic": ("plastic", [.029, .023, .030], .52),
             "termination": ("metal", [.83, .80, .76], .37)}


def solids():
    import cadquery as cq

    core = cq.Workplane("XY").box(3.188, 1.60, 1.088).translate((0, 0, .55))
    yield "ceramic", core.edges("|Z").fillet(.021).val()
    for sign in (-1, 1):
        trace = cq.Workplane("XY").box(2.60, .55, .006)
        yield "termination", trace.translate((sign * .30, sign * .425, 1.097)).val()
        end = cq.Workplane("XY").box(.006, 1.40, 1.088).translate((sign * 1.597, 0, .55))
        gap = cq.Workplane("XY").box(.02, .40, 1.60).translate((sign * 1.597, 0, -.02))
        yield "termination", end.cut(gap).val()
        for y in (-.45, .45):
            pad = cq.Workplane("XY").box(.60, .50, .006)
            yield "termination", pad.translate((sign * 1.30, y, .003)).val()
