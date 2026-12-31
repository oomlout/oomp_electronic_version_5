"""Display-only ST pressure sensor. Port and terminal drawing Fig. 22."""
PART = "electronic_ic_sensor_pressure_hlga_10_stmicroelectronics_lps25hbtr"
PACKAGE = "st_lps25hb"
BOUNDS = [2.5, 2.5, .76]
PAGE = 46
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
    body = block(0, 0, .012, 2.5, 2.5, .748).edges("|Z").fillet(.032).faces(">Z").edges().chamfer(.025)
    dot = cq.Workplane("XY", origin=(-0.95, 0.95, .756)).circle(.09).extrude(.004)
    yield "pin_indicator", dot.val()
    aperture = block(0.145, -0.35, .705, 1.13, 1.12, .08)
    body = body.cut(aperture).cut(dot)
    silicon = block(0.145, -0.35, .705, 1.13, 1.12, .035)
    for dx in (-.35, .35):
        for dy in (-.33, .33):
            pore = cq.Workplane("XY", origin=(.145 + dx, -.35 + dy, .704)).circle(.01).extrude(.04)
            silicon = silicon.cut(pore)
    yield "silicon", silicon.val()
    yield "coating", body.val()
    for sign in (-1, 1):
        for x in (-0.6, 0, 0.6):
            yield "termination", block(x, sign * 0.92, 0, 0.3, 0.45, .012).val()
        for y in (-0.6/2, 0.6/2):
            yield "termination", block(sign * 0.92, y, 0, 0.45, 0.3, .012).val()
