"""DS000693 v7, Figure 153. VCSEL left and pin 1 lower left. No trace code."""
PART = "electronic_ic_sensor_time_of_flight_multizone_olga_12_ams_tmf8821_1a"
MPN = "TMF8821-1A"
PACKAGE = "ams_olga12"
REVIEWED_FOOTPRINT = "Sensor_Distance:AMS_OLGA12"
ONLINE_DRAWING = "https://www.scribd.com/document/888915203/TMF882X-DS000693-7-00"
BOUNDS = [4.6, 2., 1.4]
MATERIALS = {"substrate": ("plastic", [.070, .056, .050], .48),
             "coating": ("plastic", [.021, .019, .021], .35),
             "lens": ("lens", [.067, .037, .068], .14),
             "pin_indicator": ("plastic", [.007, .006, .008], .52),
             "termination": ("metal", [.75, .43, .09], .35)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in range(6):
        for y in (-.675, .675):
            yield "termination", box(.82*x-2.05, y, 0, .35, .5, .022).edges("|Z").fillet(.024).val()
    yield "substrate", box(0, 0, .022, 4.6, 2., .178).val()
    shell = box(0, 0, .2, 4.6, 2., 1.2).edges("|Z").fillet(.09).edges(">Z").fillet(.043)
    for x, w, d, edge in ((-1.235, 1.03, 1.154, .165), (1.119, 1.168, 1.304, .196)):
        shell = shell.cut(box(x, 0, 1.32, w, d, .2).edges("|Z").fillet(.20))
        hole = box(x, 0, 1.205, w-edge*2, d-edge*2, .21).edges("|Z").fillet(.124)
        shell = shell.cut(hole)
        yield "lens", box(x, 0, 1.205, w-edge*2, d-edge*2, .092).edges("|Z").fillet(.124).edges(">Z").fillet(.025).val()
    dot = cq.Workplane("XY", origin=(-1.972, -.739, 1.37)).circle(.107)
    yield "coating", shell.cut(dot.extrude(.09)).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-1.972, -.739, 1.37)).circle(.107).extrude(.009).val()
