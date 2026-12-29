"""ESP32-WROOM-32UE, Espressif v1.6 fig. 9. External antenna connector at top right."""
PART = "electronic_module_wifi_espressif_esp32_wroom_32ue_n16"
PACKAGE = "esp32_wroom_32ue_n16"
BOUNDS = [18., 19.2, 3.2]
PAGE = 25
MARKING = dict(policy="verified_literal", text="ESP32-WROOM-32UE", physical_aspect=True,
               maximum_width_mm=11.7, maximum_height_mm=1.12, offset_x_mm=.23, offset_y_mm=3.25,
               photograph_url="https://www.sparkfun.com/media/catalog/product/1/7/17381-SparkFun_Thing_Plus_-_ESP32_WROOM__U.FL_-01.jpg?optimize=low&bg-color=255,255,255&fit=bounds&height=700&width=700&canvas=700:700")
INK = ("plastic", [.75, .73, .69], .48)
MATERIALS = {"carrier": ("plastic", [.018, .017, .022], .44),
             "coating": ("metal", [.39, .38, .36], .39),
             "dielectric": ("plastic", [.83, .79, .68], .42),
             "termination": ("metal", [.83, .49, .14], .31)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    edges = [(side*9., 8.41-1.27*i, -side, 0) for side in (-1, 1) for i in range(14)]
    edges.extend(((i-4.5)*1.27, -9.6, 0, 1) for i in range(10))
    holes = [(x,y) for x,y,_,_ in edges]
    clearance = cq.Workplane("XY").pushPoints(holes).circle(.31).extrude(.8, combine=False)
    yield "carrier", box(0, 0, .025, 18., 19.2, .75).cut(clearance).val()
    for x, y, dx, dy in edges:
        def land(length, z, h):
            return box(x+dx*length/2, y+dy*length/2, z,
                       length if dx else .9, .9 if dx else length, h)

        bore = cq.Workplane("XY", origin=(x, y, -.01)).circle(.275).extrude(.82)
        shell = cq.Workplane("XY", origin=(x, y, .025)).circle(.31).extrude(.75)
        yield "termination", (land(.85, 0, .025).union(land(.45, .775, .025))
                              .union(shell.intersect(land(.45, .025, .75))).cut(bore).val())
    for x in (-2.9, -1.5, -.1):
        for y in (-.33, 1.07, 2.47):
            yield "termination", box(x, y, 0, .9, .9, .025).val()
    outline = [(-7.83,-8.5),(7.82,-8.5),(7.82,4.55),(2.92,4.55),(2.92,9.),(-7.83,9.)]
    lid = cq.Workplane("XY", origin=(0,0,.8)).polyline(outline).close().extrude(2.4)
    yield "coating", lid.edges("|Z").fillet(.25).edges(">Z").fillet(.12).val()
    yield "dielectric", box(5.73, 6.53, .8, 2.6, 2.6, .38).edges("|Z").fillet(.24).val()
    base = cq.Workplane("XY", origin=(5.73, 6.53, 1.18))
    yield "termination", base.circle(1.).circle(.82).extrude(.87).edges(">Z").fillet(.04).val()
    yield "dielectric", base.circle(.82).circle(.21).extrude(.34).val()
    yield "termination", base.circle(.21).extrude(.75).edges(">Z").fillet(.08).val()
