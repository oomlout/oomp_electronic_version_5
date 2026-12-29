"""ESP32-C6-MINI-1 v1.5 fig. 10-1, PCB antenna up. Adafruit 5933-11 shield lettering."""
PART = "electronic_module_wifi_espressif_esp32_c6_mini_1_n4"
PACKAGE = "esp32_c6_mini_1_n4"
BOUNDS = [13.2, 16.6, 2.4]
PAGE = 41
MARKING = dict(policy="verified_literal", text="ESP32-C6-MINI-1", physical_aspect=True,
               maximum_width_mm=6.9, maximum_height_mm=.68, offset_x_mm=.51, offset_y_mm=-.56,
               photograph_url="https://cdn-shop.adafruit.com/970x728/5933-11.jpg")
INK = ("plastic", [.124, .119, .116], .47)
MATERIALS = {"carrier": ("plastic", [.022, .021, .026], .43),
             "coating": ("metal", [.63, .61, .57], .34),
             "trace": ("plastic", [.054, .051, .055], .36),
             "termination": ("metal", [.8, .49, .15], .31),
             "dot": ("plastic", [.009, .008, .007], .49)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "carrier", box(0, 0, .025, 13.2, 16.6, .775).val()
    for side in (-1, 1):
        for i in range(-5, 6):
            yield "termination", box(side*5.9, -2.7+i*.8, 0, .8, .4, .025).val()
        for i in range(-6, 7):
            yield "termination", box(i*.8, -2.7+side*4.9, 0, .4, .8, .025).val()
        for y in (-7.65, 2.25):
            yield "termination", box(side*5.95, y, 0, .7, .7, .025).val()
    for x in (-1.975, 0, 1.975):
        for y in (-4.675, -2.7, -.725):
            pad = box(x, y, 0, 1.45, 1.45, .025)
            if x < 0 and y == -.725:
                pad = pad.edges("|Z and <X and >Y").chamfer(.6)
            yield "termination", pad.val()
    lid = box(0, -2.705, .8, 11.95, 9.95, 1.6).edges("|Z").fillet(.31).edges(">Z").fillet(.16)
    pit = cq.Workplane("XY", origin=(-4.38, -6.15, 2.34)).circle(.25).extrude(.09)
    yield "coating", lid.cut(pit).val()
    yield "dot", cq.Workplane("XY", origin=(-4.38, -6.15, 2.34)).circle(.249).extrude(.009).val()
    for x in (-6., -4.45, -2.45, -.34, 1.77, 3.88, 5.99):
        bottom = 2.83 if x < -4 else 3.63 if x > 5 else 4.73
        yield "trace", box(x, (7.7+bottom)/2, .8, .5, 7.7-bottom, .022).val()
    for x0, x1, y in [(-6., -2.45, 7.7), (-2.45, -.34, 4.73), (-.34, 1.77, 7.7),
                      (1.77, 3.88, 4.73), (3.88, 5.99, 7.7)]:
        yield "trace", box((x0+x1)/2, y, .8, x1-x0+.5, .5, .024).val()
