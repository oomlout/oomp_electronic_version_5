"""Everlight DPT-0000303 p. 2. Green marks identify the collector."""
PART = "electronic_sensor_ambient_light_phototransistor_0805_everlight_pt17_21c_l41_tr8"
PACKAGE = "pt17_21c_l41_tr8"
BOUNDS = [2, 1.25, 1]
PAGE = 2
MATERIALS = {
    "substrate": ("plastic", [.79, .76, .69], .44),
    "termination": ("metal", [.74, .72, .68], .31),
    "resin": ("lens", [.94, .96, .98], .05),
    "collector_mark": ("plastic", [.015, .46, .052], .43),
    "sensor": ("metal", [.085, .041, .082], .26),
    "wire": ("metal", [.92, .64, .19], .22),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    base = box(0, 0, .025, 2, 1.25, .55)
    for sign in (-1, 1):
        hole = cq.Workplane("XY", origin=(sign, 0, 0)).circle(.20).extrude(.60)
        base = base.cut(hole)
        terminal = box(sign*.8, 0, 0, .4, 1.05, .025).cut(hole)
        wall = cq.Workplane("XY", origin=(sign, 0, 0)).circle(.20).circle(.176).extrude(.6)
        terminal = terminal.union(wall.intersect(box(0, 0, 0, 2, 1.25, .6)))
        yield "termination", terminal.union(box(sign*.81, 0, .575, .38, .85, .025).cut(hole)).val()
        points = [(-.98, sign*.625), (-.4, sign*.625), (-.4, sign*.425), (-.73, sign*.425)]
        mark = cq.Workplane("XY", origin=(0, 0, .575)).polyline(points).close().extrude(.01)
        yield "collector_mark", mark.val()
    yield "substrate", base.val()
    lens = (cq.Workplane("XY", origin=(0, 0, .60)).rect(1.4, 1.25)
            .workplane(offset=.40).rect(1.35, 1.21).loft().edges(">Z").fillet(.022))
    yield "resin", lens.cut(box(0, 0, .59, 1.23, 1.08, .37)).val()
    yield "sensor", box(-.12, 0, .575, .59, .58, .11).val()
    yield "termination", box(.51, 0, .575, .22, .39, .025).val()
    wire = cq.Workplane("XZ").moveTo(.5, .6).threePointArc((.32, .84), (.05, .685))
    yield "wire", cq.Workplane("XY", origin=(.5, 0, .60)).circle(.012).sweep(wire).val()
