"""ESP32-WROOM-32D, Espressif v2.8 figure 8. Antenna at top, mm."""
PART = "electronic_module_wifi_espressif_esp32_wroom_32d_n4"
PACKAGE = "esp32_wroom_32d_n4"
BOUNDS = [18., 25.5, 3.1]
PAGE = 36
MARKING = dict(policy="verified_literal", text="ESP32-WROOM-32D", physical_aspect=True,
               maximum_width_mm=12.3, maximum_height_mm=1.07, offset_x_mm=0., offset_y_mm=2.35,
               photograph_url="https://assets.lcsc.com/images/lcsc/900x900/20230108_Espressif-Systems-ESP32-WROOM-32D-N4_C473012_front.jpg")
INK = ("plastic", [.75, .73, .69], .48)
MATERIALS = {"carrier": ("plastic", [.018, .017, .022], .44),
             "coating": ("metal", [.39, .38, .36], .39),
             "trace": ("plastic", [.041, .039, .044], .42),
             "termination": ("metal", [.83, .49, .14], .31)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    edges = [(side*9., 6.43-1.27*i, -side, 0) for side in (-1, 1) for i in range(14)]
    edges.extend(((i-4.5)*1.27, -12.75, 0, 1) for i in range(10))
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
    yield "termination", box(-1.50, -2.46, 0, 3.6, 3.6, .025).val()
    lid = box(0, -3.06, .8, 15.8, 17.6, 2.3).edges("|Z").fillet(.26).edges(">Z").fillet(.14)
    vent = cq.Workplane("XY", origin=(-5.85, -10.2, 2.8)).circle(.25).extrude(.40)
    yield "coating", lid.cut(vent).val()

    # Continuous masked meander. The shape is illustrative and has no RF function.
    trace = [(-6.9, 7.27), (-6.9, 11.86), (-4.60, 11.86), (-4.60, 9.1),
             (-2.25, 9.1), (-2.25, 11.86), (.1, 11.86), (.1, 9.1),
             (2.45, 9.1), (2.45, 11.86), (6.9, 11.86), (6.9, 6.24)]
    track = box(4.57, 8.88, .775, .68, 5.28, .021)
    for (x, y), (u, v) in zip(trace, trace[1:]):
        track = track.union(box((x+u)/2, (y+v)/2, .775, abs(x-u)+.68, abs(y-v)+.68, .021))
    yield "trace", track.val()
