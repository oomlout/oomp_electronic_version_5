"""HopeRF RFM95W p. 120 and SparkFun board photographs. ANT at lower right."""
PART = "electronic_module_lora_915_mhz_hoperf_rfm95w_915s2"
PACKAGE = "rfm95w_915s2"
BOUNDS = [16., 16., 1.8]
PAGE = 120
MARKING = dict(policy="verified_literal", text="H\nRF96", physical_aspect=True,
               maximum_width_mm=3.57, maximum_height_mm=1.98, rotation_degrees=180,
               offset_x_mm=-1.64, offset_y_mm=1.53)
INK = ("plastic", [.53, .50, .46], .48)
MATERIALS = {
    "substrate": ("plastic", [.008, .116, .056], .33),
    "coating": ("plastic", [.015, .014, .018], .44),
    "termination": ("metal", [.82, .56, .16], .29),
    "solder": ("metal", [.68, .66, .63], .38),
    "ceramic": ("plastic", [.36, .27, .19], .48),
    "chip": ("plastic", [.013, .018, .021], .45),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    board = box(0, 0, .02, 16, 16, .96)
    tools = []
    for sign in (-1, 1):
        for y in range(-7, 8, 2):
            pad = box(sign*7.23, y, 0, 1.54, 1.28, 1).edges("|Z").fillet(.10)
            plane = cq.Workplane("XY", origin=(sign*8, y, 0))
            pad = pad.cut(plane.circle(.4).extrude(1))
            pad = pad.cut(cq.Workplane("XY", origin=(sign*6.97, y, 0)).circle(.32).extrude(1))
            tools.append(box(sign*7.23, y, 0, 1.54, 1.28, 1).edges("|Z").fillet(.1).val())
            yield "termination", pad.val()
    yield "substrate", board.cut(cq.Compound.makeCompound(tools)).val()
    body = box(-1.64, 2.42, .98, 6, 6, .82).edges("|Z").fillet(.075).edges(">Z").fillet(.04)
    dot = cq.Workplane("XY", origin=(.64, .12, 1.79)).circle(.22).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
    for sign in (-1, 1):
        for i in range(8):
            u = (i-3.5)*.65
            yield "solder", box(-1.64+3.14*sign, 2.42+u, .98, .28, .32, .12).val()
            yield "solder", box(-1.64+u, 2.42+3.14*sign, .98, .32, .28, .12).val()
    yield "solder", box(3.93, 5.61, .98, 2.52, 3.16, .64).edges("|Z").fillet(.28).val()
    yield "chip", box(-2.12, -6.20, .98, 2.03, 1.6, .58).val()
    for row, (y, xs) in enumerate([
            (6.77, [-4.63, -2.94, .02, 1.7]),
            (3.20, [2.89, 4.56]), (2.17, [3.86]), (1.09, [2.89, 4.56]),
            (-.13, [3.84]), (-1.48, [-4.37, -2.57, -.77, 1.03, 3.09, 4.83]),
            (-2.70, [-4.36, -2.07, .08, 1.87, 4.09]),
            (-3.88, [-4.36, -2.34, -.34, 1.56, 3.7]),
            (-5.32, [-4.38, .05, 1.91, 4.25]), (-6.68, [-4.33, .05, 1.89, 4.25])]):
        for j, x in enumerate(xs):
            yield "solder", box(x, y, .98, 1.22, .64, .41).edges("|Z").fillet(.043).val()
            yield "chip" if (j+row)%3 else "ceramic", box(x, y, 1.39, .76, .64, .043).val()
