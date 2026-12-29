"""QC032TM50TP Rev C, viewing face and contact fingers up."""
PART = "electronic_display_tft_3_2_inch_240_x_320_pixel_50_pin_unknown_qc032tm50tp"
PACKAGE = "qc032tm50tp"
PAGE = 1
BOUNDS = [53.64, 105.64, 3.50]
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

    yield "frame", box(0, 14.07, 0, 53.64, 77.50, 1.8).edges("|Z").fillet(.3).val()
    yield "coating", box(0, 14.065, 1.8, 53.30, 75.45, 1.15).val()
    face = box(0, 14.065, 2.95, 53.30, 75.45, .55)
    active = box(0, 17.07, 3.25, 48.60, 64.80, .30)
    yield "coating", face.cut(active).val()
    yield "lens", box(0, 17.07, 3.25, 48.60, 64.80, .249).val()

    # Datum at tail tip Y=-52.82. Shoulder extends 4.20 beyond the right edge.
    tail = box(0, -46.07, 1.28, 25.5, 13.5, .10)
    shoulder = box(-1.26, -32.50, 1.28, 36.42, 13.64, .10)
    flex = tail.union(shoulder)
    for x, width in [(-17.0, 4.0), (14.7, 3.2)]:
        flex = flex.union(box(x, -25.18, 1.28, width, 1, .10))
    yield "flex", flex.edges("|Z").fillet(.15).val()
    yield "coating", box(0, -50.32, 1.10, 25.5, 5, .18).val()
    for i in range(50):
        yield "termination", box(0.5*(24.5-i), -51.07, 1.38, .35, 3.5, .02).val()
