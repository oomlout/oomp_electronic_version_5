"""ESP32-S2-WROOM per Espressif v1.5 fig. 8. Antenna up."""
PART = "electronic_module_wifi_espressif_esp32_s2_wroom"
PACKAGE = "esp32_s2_wroom"
BOUNDS = [18., 31., 3.3]
PAGE = 23
MARKING = dict(policy="verified_literal", text="ESP32-S2-WROOM", physical_aspect=True,
               maximum_width_mm=8.7, maximum_height_mm=.89, offset_x_mm=-2.41, offset_y_mm=5.77,
               photograph_url="https://cdn.sparkfun.com//assets/parts/1/6/8/6/2/17743-SparkFun_Thing_Plus_-_ESP32-S2_WROOM-01.jpg")
INK = ("plastic", [.75, .73, .69], .48)
MATERIALS = {"carrier": ("plastic", [.018, .017, .022], .44),
             "coating": ("metal", [.39, .38, .36], .39),
             "trace": ("plastic", [.033, .031, .036], .43),
             "termination": ("metal", [.83, .49, .14], .31)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    edges = [(side*9., 8.-1.50*i, -side, 0) for side in (-1, 1) for i in range(16)]
    edges.extend(((i-4.5)*1.50, -15.5, 0, 1) for i in range(10))
    holes = [(x,y) for x,y,_,_ in edges]
    clearance = cq.Workplane("XY").pushPoints(holes).circle(.31).extrude(.8, combine=False)
    yield "carrier", box(0, 0, .025, 18., 31., .75).cut(clearance).val()
    for x, y, dx, dy in edges:
        def land(length, z, h):
            return box(x+dx*length/2, y+dy*length/2, z,
                       length if dx else .9, .9 if dx else length, h)

        bore = cq.Workplane("XY", origin=(x, y, -.01)).circle(.275).extrude(.82)
        shell = cq.Workplane("XY", origin=(x, y, .025)).circle(.31).extrude(.75)
        yield "termination", (land(.85, 0, .025).union(land(.45, .775, .025))
                              .union(shell.intersect(land(.45, .025, .75))).cut(bore).val())
    for x in (-2.69, -1.19, .31):
        for y in (-1.55, -.05, 1.45):
            yield "termination", box(x, y, 0, 1., 1., .025).val()
    outline = [(-7.92,-14.42),(7.92,-14.42),(7.92,4.88),(2.52,4.88),(2.52,8.48),(-7.92,8.48)]
    lid = cq.Workplane("XY", origin=(0,0,.8)).polyline(outline).close().extrude(2.5)
    yield "coating", lid.edges("|Z").fillet(.25).edges(">Z").fillet(.12).val()
    for x in (-7.4, -5., -2.6, -.2, 2.2, 4.6, 6.6):
        y = 11.96 if -6 < x < 4 else 9.35
        yield "trace", box(x, (y+14.7)/2, .8, .83, 14.7-y, .01).val()
    for x, w, y in [(-6.2, 3.23, 14.7), (-3.8, 3.23, 11.96), (-1.4, 3.23, 14.7),
                    (1., 3.23, 11.96), (4.4, 5.23, 14.7)]:
        yield "trace", box(x, y, .8, w, .82, .012).val()
    yield "coating", box(6.5, 6.3, .8, 2.1, .94, .42).edges("|Z").fillet(.12).val()
