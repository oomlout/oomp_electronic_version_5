"""A6282ELPTR-T display model. Allegro 6282-DS Rev. 4. PDF pp. 1–2 ratings and 4000-piece reel order, p. 4 LP pinout, pp. 9–10 current and layout, p. 12 MO-153 ADT outline and PCB layout."""
PART = "electronic_ic_driver_led_16_channel_tssop_24_ep_allegro_microsystems_a6282elptr_t"
PACKAGE = "allegro_a6282_lp"
BOUNDS = [7.8, 6.4, 1.15]
PAGE = 12
MATERIALS = {"coating": ("plastic", [.022, .021, .021], .38),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["pin_indicator"] = ("plastic", [.12, .115, .11], .40)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    mould = box(0, 0, .10, 7.8, 4.4, 1.05, .11)
    yield "coating", mould.cut(disc(-3.27, -1.54, 1.10, .245, .11))
    yield "pin_indicator", disc(-3.27, -1.54, 1.098, .245, .005)
    yield "termination", box(0, 0, 0, 4.32, 3., .115, .014)
    path = [(2.12, .64), (2.57, .64), (2.74, .15), (3.20, .15),
            (3.20, 0), (2.60, 0), (2.43, .49), (2.12, .49)]
    for sign in (-1, 1):
        for i in range(12):
            x = .65*(i-5.5)
            yield "termination", (cq.Workplane("YZ", origin=(x-.125, 0, 0))
                                  .polyline([(y*sign, z) for y,z in path])
                                  .close().extrude(.25).edges("|X").fillet(.051).val())
