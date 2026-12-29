"""Nordic PS 2.2 fig. 123, PCN 134 fig. 1. Bottom metal in top-view coordinates."""
PART = "electronic_module_cellular_lte_m_nb_iot_gps_nordic_semiconductor_nrf9160_sica_r"
PACKAGE = "nrf9160_sica_r"
PAGE = 514
BOUNDS = [16., 10.5, 1.04]
MARKING = dict(policy="verified_literal", text="Nordic Semiconductor ASA\nnRF9160 SICA",
               maximum_width_mm=8.85, maximum_height_mm=1.18, offset_x_mm=-2., offset_y_mm=3.85)
INK = ("plastic", [.76, .72, .67], .51)
MATERIALS = {"substrate": ("plastic", [.022, .021, .018], .45),
             "coating": ("metal", [.34, .31, .275], .50),
             "index": INK,
             "termination": ("metal", [.91, .61, .21], .32)}


def lands():
    # Corner pads have a 0.65 mm interval to the first pin in each row.
    for sign in (-1, 1):
        for i in range(-9, 10):
            yield sign*7.75, i*.5, .30
        for i in range(-15, 15):
            yield i*.5 + .25, sign*5., .30
        for end in (-7.75, 7.75):
            yield end, sign*5., .30
        for start in (-5.75, -1.75, 3.25):
            for i in range(4):
                yield start + i*.5, sign*4.35, .30
    for i in range(-3, 4):
        for j in range(-2, 3):
            yield i*2., j*1.60, .80


def solids():
    import cadquery as cq

    def plane(z, x=0, y=0):
        return cq.Workplane("XY", origin=(x, y, z))

    yield "substrate", plane(.015).rect(16, 10.5).extrude(.185).edges("|Z").fillet(.08).val()
    cover = (plane(.20).rect(16, 10.5).extrude(.84)
             .edges("|Z").fillet(.09).edges(">Z").fillet(.058))
    dot = plane(1.035, -7.17, 4.38).circle(.263).extrude(.005)
    yield "index", dot.val()
    yield "coating", cover.cut(dot).val()
    for x, y, size in lands():
        yield "termination", plane(0, x, y).rect(size, size).extrude(.015).val()
