"""SIM5320A Nominal display model in millimetres."""
PART = "electronic_module_cellular_3g_simcom_sim5320a"
PACKAGE = "sim5320a"
BOUNDS = [30, 30, 2.9]
PAGE = 18
MARKING = dict(policy="verified_literal", text="SIM5320A", physical_aspect=True,
               maximum_width_mm=10.2, maximum_height_mm=2.1, offset_x_mm=4.0, offset_y_mm=6.7)
INK = ("plastic", [.027,.024,.030], .45)
MATERIALS = {
    "substrate": ("plastic", [.022, .138, .044], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("plastic", [.88, .87, .82], .45),
    "shield": ("metal", [.66, .65, .62], .34),
    "stripe": ("plastic", [.63, .018, .032], .41),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "substrate", box(0, 0, .03, 30, 30, 1.17).edges("|Z").fillet(.25).val()
    for s in (-1, 1):
        for i in range(20):
            v = i - 9.5
            for x, y, w, d in ((s*14.60,v,.8,.6), (v,s*14.60,.6,.8)):
                yield "termination", box(x, y, 0, w, d, .03).val()
                yield "termination", box(x, y, 1.2, w, d, .018).val()
    outline = [(-14.17,-14.17),(14.17,-14.17),(14.17,14.17),(-12.6,14.17),(-14.17,12.6)]
    shield = cq.Workplane("XY", origin=(0,0,1.2)).polyline(outline).close().extrude(1.66)
    yield "shield", shield.edges("|Z").fillet(.37).edges(">Z").fillet(.22).val()
    label = box(0, 0, 2.86, 21.6, 21.6, .04)
    banner = box(0, 10.35, 2.88, 21.6, .9, .02).union(box(-7,7.35,2.88,7.6,5.1,.02))
    yield "coating", label.cut(banner).val()
    yield "stripe", banner.val()
