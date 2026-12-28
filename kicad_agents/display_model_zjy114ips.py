"""ZJY114IPS Rev A p. 5. Unfolded, front face up, no transport film."""
PART = "electronic_display_tft_1_14_inch_135_x_240_pixel_13_pin_zhongjingyuan_zjy114ips"
PACKAGE = "zjy114ips"
PAGE = 5
BOUNDS = [17.60, 46.85, 1.60]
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

    yield "frame", box(0, 7.925, 0, 17.6, 31, .96).edges("|Z").fillet(.16).val()
    yield "coating", box(0, 7.925, .96, 17.42, 30.82, .46).edges("|Z").fillet(.12).val()
    face = box(0, 9.375, 1.42, 16.80, 27.10, .18)
    active = box(0, 9.37, 1.535, 14.864, 24.912, .12)
    yield "coating", face.cut(active).val()
    yield "lens", box(0, 9.37, 1.535, 14.864, 24.912, .064).val()
    outline = [(-3.1, -7.575), (3.5, -7.575), (3.5, -10.575), (6.2, -18.20),
               (6.2, -23.425), (-6.2, -23.425), (-6.2, -10.575), (-3.1, -10.575)]
    flex = cq.Workplane("XY", origin=(0, 0, 1.13)).polyline(outline).close().extrude(.09)
    for x in (-5.20, 5.20):
        flex = flex.cut(cq.Workplane("XY", origin=(x, -19.425, 1)).circle(.5).extrude(.4))
    yield "flex", flex.edges("|Z").fillet(.30).val()
    for i in range(13):
        x = (6-i)*.70
        yield "termination", box(x, -22.425, 1.22, .35, 2, .02).val()
        yield "termination", box(x, -22.575, 1.11, .35, 1.7, .02).val()
