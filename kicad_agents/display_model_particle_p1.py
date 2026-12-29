"""Particle P1, antenna upwards. Mechanical and contact views on p. 18."""
PART = "electronic_module_wifi_particle_p1reel"
PACKAGE = "particle_p1"
PAGE = 18
BOUNDS = [20., 28., 2.]
MARKING = dict(policy="verified_literal", text="WM-N-BM-14-S", physical_aspect=True,
               maximum_width_mm=7.3, maximum_height_mm=.66,
               offset_x_mm=-3.5, offset_y_mm=-9.6)
INK = ("metal", [.57, .56, .53], .48)
MATERIALS = {
    "pcb": ("plastic", [.009, .129, .042], .44),
    "termination": ("metal", [.91, .60, .20], .26),
    "coating": ("metal", [.226, .226, .209], .31),
    "ceramic": ("plastic", [.76, .73, .63], .42),
}


def lands():
    for side in (-1, 1):
        for i in range(15):
            yield side*9.3, 1.5-i, .8, .60
        for i in range(17):
            yield i-8, -5.5+side*7.7, .60, .80
        yield side*9.12, 13.12, 1., 1.
    for x in (-3.5, 0., 3.5):
        for y in (-2.5, -5.5, -8.5):
            yield x, y, 1., 1.


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x, y, w, d in lands():
        yield "termination", box(x, y, 0, w, d, .03).val()
    yield "pcb", box(0, 0, .03, 20, 28, .71).edges("|Z").fillet(.10).val()
    shield = [(-9.8,-13.8), (9.8,-13.8), (9.8,2.83), (1.4,2.83), (1.4,-1.52), (-9.8,-1.52)]
    can = cq.Workplane("XY", origin=(0,0,.74)).polyline(shield).close().extrude(1.26)
    dimple = cq.Workplane("XY", origin=(-7.,-3.3,1.95)).circle(.58).extrude(.1)
    yield "coating", can.edges("|Z").fillet(.15).edges(">Z").fillet(.09).cut(dimple).val()
    patch = [(-7,13.6),(7,13.6),(7,7.2),(-3,7.2),(-3,9.2),(-5,9.2),(-5,6.2),
             (7,6.2),(7,2.9),(6,2.9),(6,5.2),(-.3,5.2),(-.3,3.5),(-1,3.5),(-1,5.2),(-7,5.2)]
    yield "termination", cq.Workplane("XY", origin=(0,0,.74)).polyline(patch).close().extrude(.026).val()
    yield "ceramic", box(-7.6,.86,.74,2.68,2.55,.54).val()
    for radius, inside in ((1.02,.81),(.21,0)):
        ring = cq.Workplane("XY", origin=(-7.6,.86,1.28)).circle(radius)
        if inside:
            ring = ring.circle(inside)
        yield "termination", ring.extrude(.70).val()
