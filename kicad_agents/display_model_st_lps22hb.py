"""Display-only ST pressure sensor. Port and terminal drawing Fig. 23."""
PART = "electronic_ic_sensor_pressure_hlga_10_stmicroelectronics_lps22hbtr"
PACKAGE = "st_lps22hb"
BOUNDS = [2.0, 2.0, .76]
PAGE = 47
MATERIALS = {
    "coating": ("plastic", [.028, .029, .033], .5),
    "termination": ("metal", [.68, .67, .63], .32),
    "pin_indicator": ("plastic", [.26, .255, .22], .53),
    "silicon": ("metal", [.115, .096, .145], .20),
}


def solids():
    import cadquery as cq

    def block(x, y, z, width, depth, height):
        return cq.Workplane("XY").box(width, depth, height).translate((x, y, z + height / 2))

    # Component side up, pin 1 at upper left. Layer thicknesses illustrative.
    body = block(0, 0, .012, 2.0, 2.0, .748).edges("|Z").fillet(.032).faces(">Z").edges().chamfer(.025)
    dot = cq.Workplane("XY", origin=(-0.7, 0.7, .756)).circle(.09).extrude(.004)
    yield "pin_indicator", dot.val()
    aperture = block(0.185, -0.26, .705, 1.14, 1.1, .08)
    body = body.cut(aperture).cut(dot)
    silicon = block(0.185, -0.26, .705, 1.14, 1.1, .035)

    yield "silicon", silicon.val()
    yield "coating", body.val()
    for sign in (-1, 1):
        for x in (-0.5, 0, 0.5):
            yield "termination", block(x, sign * 0.7625, 0, 0.25, 0.275, .012).val()
        for y in (-0.5/2, 0.5/2):
            lead = block(sign * 0.7625, y, 0, 0.275, 0.25, .012)
            if sign < 0 and y > 0:
                lead = lead.edges("|Z and >X and >Y").chamfer(.07)
            yield "termination", lead.val()
