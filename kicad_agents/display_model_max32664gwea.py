"""MAX32664GWEA+ per 21-100241 Rev A, top view. The example AAAA is not a mark."""
PART = "electronic_ic_sensor_hub_biometric_wlp_16_maxim_integrated_max32664gwea_plus"
PACKAGE = "max32664gwea"
PAGE = 12
BOUNDS = [1.572, 1.554, .64]
MATERIALS = {
    "coating": ("plastic", [.025, .024, .028], .41),
    "silicon": ("metal", [.21, .20, .23], .33),
    "termination": ("metal", [.71, .70, .68], .35),
    "legend": ("plastic", [.58, .56, .53], .55),
}


def solids():
    import cadquery as cq

    yield "silicon", cq.Workplane("XY", origin=(0,0,.39)).box(1.572, 1.554, .42).val()
    cap = cq.Workplane("XY", origin=(0,0,.6195)).box(1.572, 1.554, .039)
    yield "coating", cap.edges(">Z").fillet(.006).val()
    ball = cq.Workplane("XY", origin=(0,0,.11)).sphere(.11)
    ball = ball.intersect(cq.Workplane("XY", origin=(0,0,.09)).box(.3, .3, .18)).val()
    for col in range(4):
        for row in range(4):
            yield "termination", ball.translate(((col-1.5)*.35, (1.5-row)*.35, 0))
    mark = cq.Workplane("XY", origin=(-.595,.59,.6395))
    yield "legend", mark.box(.24,.052,.001).union(mark.box(.052,.24,.001)).val()
