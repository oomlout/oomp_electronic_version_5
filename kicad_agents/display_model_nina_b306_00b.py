"""NINA-B306-00B, UBX-17052099 R11. Antenna at -Y."""
PART = "electronic_module_bluetooth_low_energy_nrf52840_u_blox_nina_b306_00b"
PACKAGE = "nina_b306_00b"
PAGE = 43
BOUNDS = [10., 15., 2.23]
MARKING = dict(policy="verified_literal", text="NINA-B306", maximum_width_mm=4.1,
               maximum_height_mm=.48, physical_aspect=True, offset_x_mm=1.1, offset_y_mm=-1.24)
INK = ("plastic", [.008, .008, .009], .46)
MATERIALS = {"carrier": ("plastic", [.067, .22, .094], .43),
             "trace": ("plastic", [.025, .105, .071], .43),
             "coating": ("plastic", [.9, .9, .88], .55),
             "cover": ("metal", [.48, .46, .41], .36),
             "pin_indicator": ("plastic", [.80, .012, .021], .46),
             "termination": ("metal", [.82, .54, .15], .33)}


def lands():
    # Figs. 4, 15 and 16, Y down. 56–71 are SparkFun local ground numbers.
    for i in range(10):
        yield i+1, -4.125, i-5.7, 1.15, .7
        yield 25-i, 4.125, i-5.7, 1.15, .7
    for i in range(5):
        yield i+11, i-2, 3.225, .7, 1.15
        yield 30-i, i-2, -5.625, .7, 1.15
    for i in range(6):
        yield i+31, -2.75, -4.25+1.1*i, .7, .7
        yield 42-i, 2.75, -4.25+1.1*i, .7, .7
    for i in range(4):
        yield 43+i, 1.65-1.1*i, -4.25, .7, .7
    for i in range(9):
        yield 47+i, 4-i, -6.85, .7, .7
    n = 56
    for j in range(4):
        for k in ((1, 2) if j % 2 else range(4)):
            yield n, 1.15*k-1.725, .525-1.15*j, .7, .7
            n += 1
    for i, (x, y) in enumerate([(-4.35, 4.3), (-4.35, 6.85), (4.35, 6.85), (4.35, 4.3)]):
        yield 68+i, x, y, .7, .7


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for _, x, y, w, d in lands():
        yield "termination", box(x, -y, 0, w, d, .03).val()
    yield "carrier", box(0, 0, .03, 10., 15., .78).val()
    yield "cover", box(0, 1.86, .81, 9.53, 10.76, 1.36).edges("|Z").fillet(.22).edges(">Z").fillet(.14).val()
    yield "coating", box(0, 1.71, 2.17, 7.5, 7.5, .05).edges("|Z").fillet(.49).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-2.51, 4.04, 2.22)).circle(.77).extrude(.01).val()
    for width, y in [(8., -4.14), (4.55, -5.77)]:
        outline = [(-width/2, y), (width/2, y), (width/2-1.47, y-1.16), (1.47-width/2, y-1.16)]
        yield "trace", cq.Workplane("XY", origin=(0, 0, .81)).polyline(outline).close().extrude(.006).val()
    for x, y in [(-1.62, -5.53), (1.62, -5.53), (-.67, -7.08), (.67, -7.08)]:
        yield "cover", box(x, y, .81, .62, .3, .25).edges("|Z").fillet(.03).val()
