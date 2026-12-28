"""NXP IMXRT1060CEC fig. 53, 196-ball 10 mm package, A1 upper left."""
PART = "electronic_ic_microcontroller_imx_rt1062_mapbga_196_nxp_mimxrt1062dvj6b"
PACKAGE = "mimxrt1062dvj6b"
BOUNDS = [10., 10., 1.43]
PAGE = 91
MARKING = dict(policy="verified_literal", text="MIMXRT1062\nDVJ6B",
               maximum_width_mm=6.0, maximum_height_mm=2.0, physical_aspect=True)
INK = ("plastic", [.42, .41, .38], .42)
MATERIALS = {
    "coating": ("plastic", [.023, .021, .029], .48),
    "ceramic": ("plastic", [.014, .034, .025], .41),
    "termination": ("metal", [.67, .64, .61], .32),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    board = cq.Workplane("XY", origin=(0, 0, .2)).box(10, 10, .24, centered=(True, True, False))
    yield "ceramic", board.val()
    body = cq.Workplane("XY", origin=(0, 0, .44)).box(9.98, 9.98, .99, centered=(True, True, False))
    body = body.edges("|Z").fillet(.03).edges(">Z").fillet(.043)
    index = cq.Workplane("XY", origin=(-3.35, 3.35, 1.42)).circle(.17).extrude(.01)
    yield "coating", body.cut(index).val()
    yield "pin_indicator", index.val()
    ball = cq.Workplane("XY", origin=(0, 0, .15)).sphere(.15)
    cap = ball.intersect(cq.Workplane("XY", origin=(0, 0, .1)).box(.4, .4, .2)).val()
    for i in range(14):
        for j in range(14):
            yield "termination", cap.translate(((i-6.5)*.65, (6.5-j)*.65, 0))
