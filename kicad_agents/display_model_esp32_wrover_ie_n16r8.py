"""ESP32-WROVER-IE, Espressif v1.9 figures 11 and 13. Connector upper right."""
PART = "electronic_module_wifi_espressif_esp32_wrover_ie_n16r8"
PACKAGE = "esp32_wrover_ie_n16r8"
BOUNDS = [18., 31.4, 3.3]
PAGE = 23
MARKING = dict(policy="verified_literal", text="ESP32-WROVER-IE", physical_aspect=True,
               maximum_width_mm=9.3, maximum_height_mm=.92, offset_x_mm=-2.53, offset_y_mm=3.45)
INK = ("plastic", [.75, .73, .69], .48)
MATERIALS = {"dielectric": ("plastic", [.9, .84, .69], .42),
             "carrier": ("plastic", [.018, .017, .022], .44),
             "coating": ("metal", [.39, .38, .36], .39),
             "trace": ("plastic", [.033, .031, .036], .43),
             "termination": ("metal", [.83, .49, .14], .31)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    edges = [(side*9., 8.26-1.27*i, -side, 0) for side in (-1, 1) for i in range(19)]
    holes = [(x,y) for x,y,_,_ in edges]
    clearance = cq.Workplane("XY").pushPoints(holes).circle(.31).extrude(.8, combine=False)
    yield "carrier", box(0, 0, .025, 18., 31.4, .75).cut(clearance).val()
    for x, y, dx, dy in edges:
        def land(length, z, h):
            return box(x+dx*length/2, y+dy*length/2, z,
                       length if dx else .9, .9 if dx else length, h)

        bore = cq.Workplane("XY", origin=(x, y, -.01)).circle(.275).extrude(.82)
        shell = cq.Workplane("XY", origin=(x, y, .025)).circle(.31).extrude(.75)
        yield "termination", (land(.85, 0, .025).union(land(.45, .775, .025))
                              .union(shell.intersect(land(.45, .025, .75))).cut(bore).val())
    for x in (-2.9, -1.5, -.1):
        for y in (1.86, .46, -.94):
            yield "termination", box(x, y, 0, .9, .9, .025).val()
    profile = [(-7.92, -15.24), (7.92, -15.24), (7.92, 5.13),
               (2.53, 5.13), (2.53, 8.85), (-7.92, 8.85)]
    lid = cq.Workplane("XY", origin=(0, 0, .8)).polyline(profile).close().extrude(2.5)
    yield "coating", lid.edges("|Z").fillet(.23).edges(">Z").fillet(.12).val()
    yield "dielectric", box(6.75, 7.35, .8, 2.6, 2.6, .35).edges("|Z").fillet(.14).val()
    rf = cq.Workplane("XY", origin=(6.75, 7.35, 1.15))
    yield "termination", rf.circle(1.).circle(.83).extrude(.90).edges(">Z").fillet(.05).val()
    yield "termination", rf.circle(.18).extrude(.78).edges(">Z").fillet(.09).val()
    for sign in (-1, 1):
        yield "termination", box(6.75+sign*1.42, 7.35, .8, .24, .6, .41).val()
    # Mask detail from shared board outline. IE uses the external connector.
    path = [(-7.4, 11.4), (-7.4, 14.9), (-5.2, 14.9), (-5.2, 12.3),
            (-2.7, 12.3), (-2.7, 14.9), (0., 14.9), (0., 12.3),
            (2.45, 12.3), (2.45, 14.9), (6.55, 14.9), (6.55, 9.95)]
    trace = box(4.35, 12.2, .8, .76, 5.4, .01)
    for (x, y), (u, v) in zip(path, path[1:]):
        trace = trace.union(box((x+u)/2, (y+v)/2, .8, abs(x-u)+.76, abs(y-v)+.76, .01))
    yield "trace", trace.val()
