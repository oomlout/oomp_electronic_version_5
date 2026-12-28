"""MS5803-14BA, Fig. 17 rotated to place pin one at upper left."""
PART = "electronic_ic_sensor_pressure_smd_8_te_connectivity_ms580314ba01_50"
PACKAGE = "ms580314ba01_50"
BOUNDS = [6.4, 6.2, 2.88]
PAGE = 14
MATERIALS = {
    "substrate": ("plastic", [.74, .72, .66], .48),
    "termination": ("metal", [.76, .72, .63], .30),
    "coating": ("metal", [.65, .64, .60], .27),
    "pin_indicator": ("plastic", [.063, .055, .046], .48),
    "gel": ("plastic", [.54, .52, .46], .13),
}


def solids():
    import cadquery as cq

    board = cq.Workplane("XY", origin=(0, 0, .02)).box(6.4, 6.2, .615, centered=(True, True, False))
    board = board.edges("|Z").chamfer(.50)
    for s in (-1, 1):
        for y in (-1.85, -.65, .65, 1.85):
            w = 2.1 if s == -1 and y == -.65 else 1.55
            cut = cq.Workplane("XY", origin=(s*3.2, y, -.01)).circle(.15).extrude(.66)
            board = board.cut(cut)
            pad = cq.Workplane("XY", origin=(s*(3.2-w/2), y, .01)).box(w, .70, .02)
            yield "termination", pad.cut(cut).val()
    yield "substrate", board.val()
    dot = cq.Workplane("XY", origin=(-2.39, 2.74, .635)).circle(.16).extrude(.007)
    yield "pin_indicator", dot.val()
    cap = cq.Workplane("XY", origin=(0, 0, .635)).circle(2.9).extrude(2.245)
    cap = cap.edges(">Z").chamfer(.15)
    opening = cq.Workplane("XY", origin=(0, 0, .635)).circle(2.20).extrude(2.32)
    yield "coating", cap.cut(opening).val()
    yield "gel", cq.Workplane("XY", origin=(0, 0, .635)).circle(2.2).extrude(1.63).val()
