"""YX240QV29-T Rev B, unfolded flex with exposed conductors facing viewer."""
PART = "electronic_display_tft_2_4_inch_240_x_320_pixel_50_pin_unknown_yx240qv29_t"
PACKAGE = "yx240qv29_t"
PAGE = 1
BOUNDS = [42.72, 90.26, 3.50]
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

    yield "frame", box(0, 15, 0, 42.72, 60.26, 1.8).edges("|Z").fillet(.27).val()
    yield "coating", box(0, 15.3, 1.8, 42.32, 59.26, 1.15).val()
    face = box(0, 15.3, 2.95, 42.32, 59.26, .55)
    active = box(0, 17.95, 3.25, 36.72, 48.96, .30)
    yield "coating", face.cut(active).val()
    yield "lens", box(0, 17.95, 3.25, 36.72, 48.96, .249).val()
    tail = box(0, -37.63, 1.28, 25.5, 15, .10)
    shoulder = box(0, -23.53, 1.28, 35.02, 13.2, .10)
    necks = [box(x, -16.03, 1.28, w, 1.8, .10) for x, w in [(-9.8, 6), (14.5, 3)]]
    yield "flex", tail.union(shoulder).union(necks[0]).union(necks[1]).edges("|Z").fillet(.45).val()
    yield "coating", box(0, -42.63, 1.10, 25.5, 5, .18).val()
    for i in range(50):
        yield "termination", box(0.5*(24.5-i), -43.38, 1.38, .35, 3.5, .02).val()
