"""ENS161-BLGM Nominal display model in millimetres."""
PART = "electronic_ic_sensor_air_quality_lga_9_sciosense_ens161_blgm"
PACKAGE = "ens161_blgm"
BOUNDS = [3, 3, 0.83]
PAGE = 43
INK = ("plastic", [.036, .033, .029], .47)
MARKING = dict(policy="verified_literal", text="161", physical_aspect=True,
               maximum_width_mm=1.03, maximum_height_mm=0.43,
               offset_x_mm=-0.18, offset_y_mm=0.04)
MATERIALS = {
    "substrate": ("plastic", [.035, .033, .029], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("metal", [.72, .70, .66], .27),
    "pin_indicator": ("metal", [.85, .65, .31], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-1.05, 0, 1.05):
        for y in (-1.05, 0, 1.05):
            yield "termination", box(x, y, 0, .7, .7, .025).val()
    yield "substrate", box(0, 0, .025, 3, 3, .11).val()
    lid = box(0, 0, .135, 2.7, 2.7, .695).edges("|Z").fillet(.24)
    lid = lid.edges(">Z").fillet(.16)
    opening = cq.Workplane("XY", origin=(-.7, .7, 0)).circle(.15).extrude(1)
    yield "coating", lid.cut(opening).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-1.34, 1.34, .135)).circle(.058).extrude(.006).val()
