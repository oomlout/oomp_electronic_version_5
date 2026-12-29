"""BMI330 BST-BMI330-DS000-03 Figs. 44–45. CY is the fixed production code."""
PART = "electronic_ic_sensor_accelerometer_gyroscope_lga_14_bosch_sensortec_bmi330"
PACKAGE = "bmi330_lga14"
PAGE = 214
BOUNDS = [3., 2.5, .83]
MARKING = dict(policy="verified_literal", text="CY", physical_aspect=True,
               maximum_width_mm=.89, maximum_height_mm=.40, offset_x_mm=.28, offset_y_mm=.31)
INK = ("plastic", [.54, .52, .47], .46)
MATERIALS = {
    "coating": ("plastic", [.038, .035, .043], .48),
    "substrate": ("plastic", [.045, .044, .057], .43),
    "termination": ("metal", [.79, .57, .22], .30),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for sign in (-1, 1):
        for y in (-.75, -.25, .25, .75):
            yield "termination", box(sign*1.1625, y, 0, .475, .25, .02).val()
        for x in (-.5, 0, .5):
            yield "termination", box(x, sign*.9125, 0, .25, .475, .02).val()
    yield "termination", box(-1.13, 1.06, .005, .23, .08, .015).val()
    yield "substrate", box(0, 0, .02, 3, 2.5, .11).val()
    body = box(0, 0, .13, 3, 2.5, .70).edges("|Z").fillet(.021).edges(">Z").fillet(.011)
    dot = cq.Workplane("XY", origin=(-.57, .31, .828)).circle(.124)
    yield "coating", body.cut(dot.extrude(.005)).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-.57, .31, .828)).circle(.124).extrude(.002).val()
