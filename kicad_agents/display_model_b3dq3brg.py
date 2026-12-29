"""Harvatek B3DQ3BRG pp. 7 and 11. Beam +X, DI at +Y, face mark by DO."""
PART = "electronic_led_3215_side_view_rgb_b3dq3brg_harvatek_b3dq3brg_05c0001l3u1930"
PACKAGE = "b3dq3brg"
PAGE = 7
BOUNDS = [1.5, 3.2, 1.0]
MATERIALS = {
    "termination": ("metal", [.88, .64, .24], .30),
    "substrate": ("plastic", [.84, .83, .76], .39),
    "mask": ("plastic", [.024, .29, .067], .35),
    "lens": ("lens", [.98, .98, .97], .13),
    "driver": ("plastic", [.04, .035, .05], .32),
    "emitter": ("metal", [.44, .48, .58], .26),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    def bore(y, z, r):
        return cq.Workplane("YZ", origin=(-.3, y, z)).circle(r).extrude(.6)

    board = box(0, 0, .5, .48, 3.2, 1.)
    for sign in (-1, 1):
        band = box(.233, sign*1.1, .5, .014, .19, 1.)
        board = board.cut(band)
        yield "mask", band.val()
        for z in (.1875, .8125):
            corner = bore(sign*1.6, round(z), .18)
            pad = box(0, sign*1.42, z, .48, .36, .375)
            board = board.cut(pad)
            face = pad.cut(corner)
            if sign == -1 and z > .5:
                dot = bore(-1.38, .73, .049).intersect(box(.235, -1.38, .73, .01, .12, .12))
                yield "driver", dot.val()
                face = face.cut(dot)
            yield "termination", face.val()
        pad = box(-.232, sign*.45, .20, .016, .40, .40)
        board = board.cut(pad)
        yield "termination", pad.val()
    yield "substrate", board.val()
    lens = (cq.Workplane("XY").moveTo(.24, -1.).threePointArc((1.26, 0), (.24, 1.))
            .close().extrude(1.).edges(">Z or <Z").fillet(.014))
    for role, y, z, w, d in (("driver", -.23, .42, .53, .60),
                              ("emitter", .32, .41, .16, .18),
                              ("emitter", .51, .65, .21, .16),
                              ("emitter", .59, .25, .21, .16)):
        chip = box(.271, y, z, .062, w, d)
        lens = lens.cut(chip)
        yield role, chip.val()
    yield "lens", lens.val()
