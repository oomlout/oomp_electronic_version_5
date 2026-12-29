"""TTM PD0922J5050S2HF rev D p1, top view, marker at right."""
PART = "electronic_ic_rf_power_divider_0805_ttm_technologies_pd0922j5050s2hf"
PACKAGE = "ttm_pd0922j5050s2hf"
BOUNDS = [2.04, 1.29, .54]
PAGE = 1
MATERIALS = {"ceramic": ("plastic", [.85, .845, .81], .48),
             "termination": ("metal", [.77, .76, .75], .32),
             "index": ("plastic", [.47, .46, .43], .47)}


def solids():
    import cadquery as cq

    substrate = cq.Workplane("XY").box(2.04, 1.29, .522).translate((0, 0, .276))
    yield "ceramic", substrate.edges("|Z").fillet(.018).edges("not |Z").chamfer(.006).val()
    for x in (-.65, 0, .65):
        for y in (-.49, .49):
            land = cq.Workplane("XY").box(.30, .22, .015).translate((x, y, .0075))
            yield "termination", land.edges("|Z").fillet(.024).val()
    for z in (.012, .537):
        yield "index", cq.Workplane("XY", origin=(.87, 0, z)).circle(.10).extrude(.003).val()
