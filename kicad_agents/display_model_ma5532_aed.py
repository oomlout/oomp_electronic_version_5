"""Coilcraft drawing 1029-1 and MA5532-AED close-up at maximum envelope."""
PART = "electronic_inductor_11_7_mm_x_3_5_mm_100_micro_henry_coilcraft_ma5532_aed"
PACKAGE = "ma5532_ae"
PAGE = 1
BOUNDS = [11.7, 3.5, 2.6]
MATERIALS = {"coating": ("plastic", [.022, .019, .020], .46),
             "winding": ("metal", [.78, .30, .082], .34),
             "termination": ("metal", [.79, .55, .17], .27),
             "label": ("plastic", [.90, .88, .85], .54),
             "legend": ("plastic", [.028, .023, .018], .44)}


def solids():
    import cadquery as cq

    def block(x, z, w, d, h):
        return cq.Workplane("XY", origin=(x, 0, z)).box(w, d, h)

    for s in (-1, 1):
        yield "coating", block(4.85*s, 1.34, 2., 3.5, 2.4).edges("|Z").fillet(.19).val()
        yield "termination", block(4.655*s, .07, .76, 3.48, .14).val()
        for side in (-1, 1):
            tab = block(4.655*s, .44, .76, .035, .81).translate((0, side*1.7325, 0))
            yield "termination", tab.val()
    yield "coating", block(0, 1.34, 7.70, 3.23, 2.17).edges("|X").fillet(.51).val()
    # Closely spaced rounded winding bands, for display only.
    band = block(0, 1.34, .094, 3.43, 2.4).edges("|X").fillet(.57).edges("not |X").chamfer(.019)
    for i in range(80):
        yield "winding", band.val().translate(((i - 39.5)*.09625, 0, 0))
    yield "label", block(0, 2.567, 11.05, 2.7, .054).edges("|Z").fillet(.58).val()
    for x, label, face, size in ((-3.04, "104", "Arial", 1.44), (1.55, "Coilcraft", "Segoe Script", 1.26)):
        ink = cq.Workplane("XY", origin=(x, 0, 2.594))
        for glyph in ink.text(label, size, .006, font=face, combine=False).val().Solids():
            yield "legend", glyph
