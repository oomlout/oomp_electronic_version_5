"""Multi-Inno MI0283QT-11 Rev 1.2. Unfolded, contact side up."""
PART = "electronic_display_tft_2_8_inch_240_x_320_pixel_50_pin_multi_inno_mi0283qt_11"
PACKAGE = "mi0283qt_11"
PAGE = 5
BOUNDS = [50.20, 96.00, 4.00]
MATERIALS = {
    "frame": ("metal", [.43, .45, .46], .36),
    "coating": ("plastic", [.006, .007, .008], .20),
    "lens": ("plastic", [.012, .016, .022], .105),
    "flex": ("plastic", [.51, .19, .014], .36),
    "termination": ("metal", [.79, .50, .21], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "frame", box(0, 13.35, 0, 50.2, 69.3, 2.2).edges("|Z").fillet(.35).val()
    yield "coating", box(0, 13.35, 2.2, 49.5, 68.6, 1.15).val()
    face = box(0, 13.35, 3.35, 49.5, 68.6, .65)
    active = box(0, 16, 3.62, 43.2, 57.6, .40)
    yield "coating", face.cut(active).val()
    yield "lens", box(0, 16, 3.62, 43.2, 57.6, .379).val()

    # FPC dimensions from the bottom edge of the module at y=-21.30.
    half = [(12.75, -48), (12.75, -34.50), (18.45, -34.50),
            (22.95, -30), (22.95, -23.80)]
    contour = half + [(-x, y) for x, y in reversed(half)]
    flex = cq.Workplane("XY", origin=(0, 0, 1.38)).polyline(contour).close().extrude(.10)
    for x in (-15.7, 15.7):
        flex = flex.union(box(x, -22.55, 1.38, 5.0, 2.52, .10))
        yield "coating", box(x, -27.7, .66, 5.0, 4.8, .72).edges("|Z").fillet(.25).val()
    yield "flex", flex.edges("|Z").fillet(.15).val()
    yield "coating", box(0, -45.25, 1.20, 25.5, 5.5, .18).val()
    for i in range(50):
        yield "termination", box(.5*(24.5-i), -46.25, 1.48, .35, 3.5, .02).val()
