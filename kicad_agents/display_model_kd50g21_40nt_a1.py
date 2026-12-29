"""On Tat Rev A page 25. Non-touch TFT viewed from the front, tail flat."""
PART = "electronic_display_tft_5_inch_800_x_480_pixel_40_pin_on_tat_industrial_company_kd50g21_40nt_a1"
PACKAGE = "kd50g21_40nt_a1"
PAGE = 25
BOUNDS = [120.7, 124.6, 3.1]
MATERIALS = {
    "frame": ("metal", [.56, .55, .53], .32),
    "coating": ("plastic", [.009, .009, .012], .21),
    "lens": ("plastic", [.016, .021, .026], .11),
    "flex": ("plastic", [.54, .20, .022], .36),
    "stiffener": ("plastic", [.014, .047, .19], .46),
    "termination": ("metal", [.79, .52, .19], .28),
    "film": ("plastic", [.063, .043, .019], .50),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    frame = box(0, 24.4, 0, 120.7, 75.8, 3.1).edges("|Z").fillet(.35)
    yield "frame", frame.cut(box(0, 26.53, 2.6, 110.6, 67.4, 1)).val()
    yield "coating", box(0, 26.53, 2.6, 110.6, 67.4, .32).val()
    yield "lens", box(0, 26.53, 2.92, 108, 64.8, .055).val()
    edge = [(-17,-13.5),(14.4,-13.5),(14.4,-40.4),(-13.69,-40.4),
            (-13.69,-62.3),(-34.19,-62.3),(-34.19,-17.7),(-17,-17.7)]
    tail = cq.Workplane("XY", origin=(0,0,.25)).polyline(edge).close().extrude(.11)
    yield "flex", tail.edges("|Z").fillet(.32).val()
    yield "stiffener", box(-23.94,-59.8,.08,20.5,5,.17).val()
    yield "film", box(-16.9,-28.8,.36,30.1,18.4,.15).val()
    for i in range(40):
        yield "termination", box(-33.69+i*.5,-60.55,.36,.3,3.5,.02).val()
