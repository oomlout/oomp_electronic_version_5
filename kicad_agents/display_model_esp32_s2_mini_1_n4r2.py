"""ESP32-S2-MINI-1 v1.6 fig. 8, PCB antenna up. Top lettering from Adafruit 5000-17."""
PART = "electronic_module_wifi_espressif_esp32_s2_mini_1_n4r2"
PACKAGE = "esp32_s2_mini_1_n4r2"
BOUNDS = [15.4, 20., 2.4]
PAGE = 24
MARKING = dict(policy="verified_literal", text="ESP32-S2-MINI-1", physical_aspect=True,
               maximum_width_mm=8.18, maximum_height_mm=.83, offset_x_mm=.64, offset_y_mm=1.02,
               photograph_url="https://cdn-shop.adafruit.com/970x728/5000-17.jpg")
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

    yield "carrier", box(0, 0, .025, 15.4, 20., .775).val()
    for side in (-1, 1):
        for i in range(-7, 8):
            yield "termination", box(side*7, -2.55+i*.85, 0, .8, .4, .025).val()
            yield "termination", box(i*.85, -2.55+side*7, 0, .4, .8, .025).val()
        for y in (-9.55, 4.45):
            yield "termination", box(side*7, y, 0, .8, .8, .025).val()
    for x in (-1.65, 0, 1.65):
        for y in (-4.2, -2.55, -.9):
            pad = box(x, y, 0, 1.2, 1.2, .025)
            if x < 0 and y == -.9:
                pad = pad.edges("|Z and <X and >Y").chamfer(.5)
            yield "termination", pad.val()
    lid = box(0, -2.725, .8, 14., 13.55, 1.6).edges("|Z").fillet(.41).edges(">Z").fillet(.21)
    pit = cq.Workplane("XY", origin=(-5.24, -7.74, 2.34)).circle(.25).extrude(.09)
    yield "coating", lid.cut(pit).val()
    yield "dot", cq.Workplane("XY", origin=(-5.24, -7.74, 2.34)).circle(.249).extrude(.009).val()
    for x in (-6.92, -5.12, -3.1, -.5, 2.1, 4.7, 7.08):
        bottom = 5.5 if x < -4 or x > 6 else 7.22
        yield "trace", box(x, (9.4+bottom)/2, .8, .57, 9.4-bottom, .022).val()
    for x0, x1, y in [(-6.92, -3.1, 9.4), (-3.1, -.5, 7.22), (-.5, 2.1, 9.4),
                      (2.1, 4.7, 7.22), (4.7, 7.08, 9.4)]:
        yield "trace", box((x0+x1)/2, y, .8, x1-x0+.57, .56, .024).val()
