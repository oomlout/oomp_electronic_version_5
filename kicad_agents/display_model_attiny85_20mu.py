"""Atmel 2586Q p. 211, 20M1 package. Drawing-based display approximation."""
PART = "electronic_ic_microcontroller_avr_8_bit_qfn_20_microchip_attiny85_20mu"
PACKAGE = "attiny85_20mu"
BOUNDS = [4., 4., .75]
PAGE = 211
MATERIALS = {"coating": ("plastic", [.019, .018, .018], .42),
             "termination": ("metal", [.66, .63, .60], .28),
             "pin_indicator": ("plastic", [.080, .078, .074], .50)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, .025, 3.998, 3.998, .725).edges("|Z").fillet(.08).edges(">Z").chamfer(.055)
    recess = cq.Workplane("XY", origin=(-1.42, 1.42, .719)).circle(.14).extrude(.07)
    yield "coating", body.cut(recess).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-1.42, 1.42, .719)).circle(.139).extrude(.002).val()
    yield "termination", box(0, 0, 0, 2.6, 2.6, .025).edges("|Z").fillet(.036).val()
    for side in (-1, 1):
        for p in (-1., -.5, 0., .5, 1.):
            yield "termination", box(side * 1.8, p, 0, .4, .23, .155).edges("|Z").fillet(.015).val()
            yield "termination", box(p, side * 1.8, 0, .23, .4, .155).edges("|Z").fillet(.015).val()
