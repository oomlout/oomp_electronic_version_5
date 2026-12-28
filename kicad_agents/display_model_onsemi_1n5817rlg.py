"""onsemi 1N5817 Rev. 11, case 59 style 1 with trimmed, formed wires."""
PART = "electronic_diode_schottky_do_41_onsemi_1n5817rlg"
PACKAGE = "onsemi_1n5817rlg"
BOUNDS = [10.96, 2.40, 3.70]
PAGE = 1
MARKING = dict(policy="verified_literal", text="1N5817", physical_aspect=True,
               maximum_width_mm=2.56, maximum_height_mm=.56, offset_x_mm=.32)
INK = ("plastic", [.63, .62, .58], .51)
MATERIALS = {
    "coating": ("plastic", [.016, .014, .015], .41),
    "termination": ("metal", [.68, .67, .65], .28),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def barrel(x, radius, length):
        return cq.Workplane("YZ", origin=(x, 0, 2.5)).circle(radius).extrude(length)

    body = barrel(-2.35, 1.20, 4.70).edges().fillet(.18)
    band = barrel(-1.95, 1.20, .43).cut(barrel(-1.96, 1.18, .45))
    yield "coating", body.cut(band).val()
    yield "pin_indicator", band.val()
    for sign in (-1, 1):
        path = (cq.Workplane("XZ").moveTo(sign*2.35, 2.5).lineTo(sign*4.08, 2.5)
                .threePointArc((sign*(4.08 + .5**.5), 1.5 + .5**.5), (sign*5.08, 1.5))
                .lineTo(sign*5.08, 0))
        wire = cq.Workplane("YZ", origin=(sign*2.35, 0, 2.5)).circle(.4).sweep(path)
        yield "termination", wire.val()
