"""LTST-C195KGJRKT p. 1. Top view. Cathodes along negative Y."""
PART = "electronic_led_0606_red_green_independent_clear_lite_on_ltst_c195kgjrkt"
PACKAGE = "lite_on_ltst_c195kgjrkt"
BOUNDS = [1.5, 1.6, .55]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.73, .71, .59], .4),
    "coating": ("lens", [.9, .9, .86], .13),
    "termination": ("metal", [.73, .72, .68], .31),
    "cathode": ("plastic", [.026, .13, .07], .52),
    "die": ("metal", [.38, .26, .12], .26),
    "wire": ("metal", [.84, .6, .26], .2),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    pcb = box(0, 0, .014, 1.5, 1.6, .152)
    for x in (-.4, .4):
        for side in (-1, 1):
            hole = cq.Workplane("XY", origin=(x, side*.8, -.01)).circle(.177).extrude(.21)
            pcb = pcb.cut(hole)
            pad = box(x, side*.6, 0, .6, .4, .014)
            pad = pad.union(box(x, side*.675, .166, .6, .25, .014))
            lining = hole.intersect(box(x, side*.68, 0, .4, .24, .18))
            slot = cq.Workplane("XY", origin=(x, side*.8, -.01)).circle(.16).extrude(.21)
            yield "termination", pad.union(lining).cut(slot).val()
    yield "ceramic", pcb.val()
    for x in (-.27, .27):
        yield "die", box(x, 0, .166, .19, .19, .052).val()
        for s in (-1, 1):
            start = cq.Vector(x, .053*s, .218)
            end = cq.Vector(x*1.3, .556*s, .18)
            path = cq.Edge.makeThreePointArc(start, cq.Vector(x*1.1, .30*s, .32), end)
            section = cq.Plane(origin=start, normal=path.tangentAt(0))
            yield "wire", cq.Workplane(section).circle(.008).sweep(path).val()
    yield "coating", box(0, 0, .18, 1.5, 1.1, .37).edges(">Z").fillet(.065).val()
    yield "cathode", (cq.Workplane("XY", origin=(0, 0, .166))
                       .polyline([(-.22, -.39), (.22, -.39), (0, -.72)])
                       .close().extrude(.009).val())
