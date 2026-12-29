"""ESP32-C6-WROOM-1, Espressif fig. 8 and SparkFun DEV-22924. Antenna up."""
PART = "electronic_module_wifi_espressif_esp32_c6_wroom_1_n16"
PACKAGE = "esp32_c6_wroom_1_n16"
BOUNDS = [18., 25.5, 3.1]
PAGE = 29
MARKING = dict(policy="verified_literal", text="ESP32-C6-WROOM-1", physical_aspect=True,
               maximum_width_mm=11., maximum_height_mm=.89, offset_y_mm=1.18)
INK = ("plastic", [.75, .73, .69], .48)
MATERIALS = {"carrier": ("plastic", [.018, .017, .022], .44),
             "coating": ("metal", [.39, .38, .36], .39),
             "trace": ("plastic", [.033, .031, .036], .43),
             "termination": ("metal", [.83, .49, .14], .31)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    edges = [(side*9., 5.26-1.27*i, -side, 0) for side in (-1, 1) for i in range(14)]
    holes = [(x,y) for x,y,_,_ in edges]
    clearance = cq.Workplane("XY").pushPoints(holes).circle(.31).extrude(.8, combine=False)
    yield "carrier", box(0, 0, .025, 18., 25.5, .75).cut(clearance).val()
    for x, y, dx, dy in edges:
        def land(length, z, h):
            return box(x+dx*length/2, y+dy*length/2, z,
                       length if dx else .9, .9 if dx else length, h)

        bore = cq.Workplane("XY", origin=(x, y, -.01)).circle(.275).extrude(.82)
        shell = cq.Workplane("XY", origin=(x, y, .025)).circle(.31).extrude(.75)
        yield "termination", (land(.85, 0, .025).union(land(.45, .775, .025))
                              .union(shell.intersect(land(.45, .025, .75))).cut(bore).val())
    for x in (-2.755, -1.505, -.255):
        for y in (.79, -.46, -1.71):
            yield "termination", box(x, y, 0, .8, .8, .025).val()
    lid = box(.12, -2.90, .80, 15.80, 17.60, 2.30)
    yield "coating", lid.edges("|Z").fillet(.23).edges(">Z").fillet(.12).val()
    # Copper below dark solder mask. Indicative trace pattern only.
    path = [(-7.2, 8.5), (-7.2, 12.), (-5., 12.), (-5., 9.45),
            (-2.5, 9.45), (-2.5, 12.), (0., 12.), (0., 9.45),
            (2.45, 9.45), (2.45, 12.), (6.55, 12.), (6.55, 6.75)]
    trace = box(4.35, 9.375, .8, .76, 5.25, .01)
    for (x, y), (u, v) in zip(path, path[1:]):
        trace = trace.union(box((x+u)/2, (y+v)/2, .8, abs(x-u)+.76, abs(y-v)+.76, .01))
    yield "trace", trace.val()
