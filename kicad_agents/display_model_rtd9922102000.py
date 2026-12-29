"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_display_oled_1_5_inch_128_x_128_pixel_white_25_pin_ritdisplay_rtd9922102000"
PACKAGE = "rtd9922102000"
BOUNDS = [33.8, 43.7, 1.41]
PAGE = 18
MATERIALS = {
    'frame': ('metal', [0.19, 0.174, 0.16], 0.42),
    'black': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'coating': ('plastic', [0.006, 0.007, 0.008], 0.2),
    'lens': ('plastic', [0.014, 0.022, 0.032], 0.1),
    'flex': ('plastic', [0.57, 0.239, 0.028], 0.26),
    'termination': ('metal', [0.94, 0.61, 0.185], 0.245),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    yield "frame", box(0, 3.6, 0, 33.8, 36.5, .7).edges("|Z").fillet(.1).val()
    yield "black", box(0, 6.45, .7, 33.8, 30.8, .52).val()
    face = box(0, 6.45, 1.22, 32.8, 29.8, .19)
    yield "coating", face.cut(box(0, 6.52, 1.34, 26.86, 26.86, .2)).val()
    yield "lens", box(0, 6.52, 1.34, 26.86, 26.86, .069).val()
    yield "black", box(0, -11.7, .7, 16, 4, .34).edges("|Z").fillet(.45).val()
    tongue = box(-.5, -19.9, .68, 18.9, 3.9, .1).edges("|Z").fillet(.4)
    for x in (-9.25, 8.25):
        tongue = tongue.cut(disc(x, -18.65, .6, .4, .3))
    yield "flex", tongue.union(box(0, -15.8, .68, 10, 5, .1)).val()
    for i in range(25):
        x = -.5 + (i-12)*.65
        for z in (.66, .78):
            pad = box(x, -20.85, z, .35, 2, .02)
            yield "termination", pad.cut(disc(x, -21.25 + .6*(i%2), z-.01, .10, .04)).val()
