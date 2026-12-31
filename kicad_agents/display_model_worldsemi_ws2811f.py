"""WS2811F display model. Worldsemi WS2811F V2.5. PDF p. 2 pinout, p. 3 electrical limits, p. 4 timing, pp. 5–6 supply examples, p. 6 package, p. 7 FSOP8 revision history. Product lists FSOP8 (23-8)."""
PART = "electronic_ic_driver_rgb_led_fsop_8_worldsemi_ws2811f"
PACKAGE = "worldsemi_ws2811f"
BOUNDS = [3.25, 2.85, 1.05]
PAGE = 6
MATERIALS = {"coating": ("plastic", [.058, .056, .055], .48),
             "termination": ("metal", [.68, .67, .63], .30)}
MARKING = dict(policy="verified_literal", text='WS2811F', rotation_degrees=0,
               physical_aspect=True, maximum_width_mm=2.11, maximum_height_mm=0.363,
               offset_x_mm=0.07, offset_y_mm=0.22)
INK = ("plastic", [.009, .009, .008], .45)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    resin = box(0, 0, .05, 3.25, 1.65, 1.0, .072)
    yield "coating", resin.cut(disc(-1.625, 0, .97, .275, .13))
    path = [(.76, .55), (1.02, .55), (1.14, .15), (1.425, .15),
            (1.425, 0), (1.02, 0), (.90, .40), (.76, .40)]
    for sign in (-1, 1):
        for x in (-1.20, -.40, .40, 1.20):
            yield "termination", (cq.Workplane("YZ", origin=(x-.175, 0, 0))
                                  .polyline([(y*sign, z) for y,z in path])
                                  .close().extrude(.35).edges("|X").fillet(.045).val())
