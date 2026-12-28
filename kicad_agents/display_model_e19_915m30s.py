"""Ebyte E19-915M30S User Manual p. 6. RF edge toward -Y."""
PART = "electronic_module_lora_915_mhz_ebyte_e19_915m30s"
PACKAGE = "e19_915m30s"
BOUNDS = [25., 40., 4.85]
PAGE = 6
MARKING = dict(policy="verified_literal", text="E19 915M30S   EBYTE\nManufacturer: EBYTE\nFCC ID: 2ALPH-E19",
               maximum_width_mm=21., maximum_height_mm=10., physical_aspect=True,
               rotation_degrees=270,
               photograph_url="https://www.sparkfun.com/media/catalog/product/1/8/18572-LoRa_1W_Breakout_-_915M30S-04.jpg")
INK = ("metal", [.76, .74, .72], .45)
MATERIALS = {
    "coating": ("metal", [.26, .26, .25], .32),
    "ceramic": ("plastic", [.66, .30, .009], .38),
    "termination": ("metal", [.80, .52, .14], .26),
    "pin_indicator": ("metal", [.64, .62, .59], .24),
    "socket": ("plastic", [.021, .025, .023], .45),
}


def lands():
    for i in range(9):
        yield [i+1, 12.1, round(3.82-2.54*i, 2), 2.5, 1.5]
        yield [i+10, -12.1, round(-16.5+2.54*i, 2), 2.5, 1.5]
    for n, x in enumerate((-7., -4.46, 4.46, 7.), 19):
        yield [n, x, 19.6, 1.5, 2.5]


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    board = box(0, 0, .025, 25., 40., 1.55)
    for n, x, y, _, _ in lands():
        pad = box(0, 0, 0, 1., 1.5, 1.60).translate((-.50, 0, 0))
        drill = cq.Workplane("XY").circle(.425).extrude(1.6)
        metal = pad.cut(drill)
        if n > 18:
            metal = metal.rotate((0, 0, 0), (0, 0, 1), -90).translate((x, -20., 0))
            slot = box(x, -19.50, 0, 1.5, 1., 1.6)
        else:
            sign = 1 if x > 0 else -1
            metal = metal.rotate((0, 0, 0), (0, 0, 1), 0 if x > 0 else 180).translate((sign*12.5, -y, 0))
            slot = box(sign*12., -y, 0, 1., 1.5, 1.6)
        board = board.cut(slot)
        yield "termination", metal.val()
    yield "ceramic", board.val()
    shield = box(0, 3.5, 1.575, 19.6, 31.4, 3.275)
    yield "coating", shield.edges("|Z").fillet(.38).edges(">Z").fillet(.24).val()
    yield "socket", box(-9.6, -16.2, 1.575, 3.1, 3.1, .56).val()
    jack = cq.Workplane("XY", origin=(-9.6, -16.2, 2.135))
    yield "pin_indicator", jack.circle(1.20).circle(.88).extrude(1.35).val()
    yield "termination", jack.circle(.22).extrude(1.24).val()
