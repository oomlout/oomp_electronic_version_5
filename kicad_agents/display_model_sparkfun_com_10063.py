"""SparkFun COM-10063, SF303GJ26 p. 1. Small locator at positive Y."""
PART = "electronic_switch_tactile_surface_mount_5_way_sparkfun_com_10063"
PACKAGE = "sf303gj26"
PAGE = 1
BOUNDS = [7.50, 7.50, 5.50]
MATERIALS = {"case": ("plastic", [.023, .022, .021], .46),
             "stem": ("plastic", [.046, .043, .039], .41),
             "cover": ("metal", [.55, .53, .47], .36),
             "termination": ("metal", [.65, .63, .56], .32)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(z, r, h):
        return cq.Workplane("XY", origin=(0, 0, z)).circle(r).extrude(h)

    base = box(0, 0, .095, 7.1, 7, 1.565).edges("|Z").chamfer(.88)
    yield "case", base.edges().fillet(.06).val()
    for side, diameter in ((1, .60), (-1, .90)):
        yield "case", disc(-.5, diameter/2, .595).edges("<Z").fillet(.05).translate((0, side*1.9, 0)).val()
        for y in (-1.4, 0., 1.4):
            yield "termination", box(side*3.26, y, 0, .98, .70, .17).edges("|Y").fillet(.045).val()
        yield "cover", box(0, side*3.59, 0, 2.4, .32, 1.73).edges("|X").fillet(.085).val()
        for y in (-2.28, 2.28):
            yield "cover", box(side*3.57, y, .58, .16, .65, 1.15).val()
    cap = box(0, 0, 1.66, 7.30, 7, .14).edges("|Z").chamfer(.85)
    yield "cover", cap.cut(disc(1.60, 2.12, .35)).edges().fillet(.03).val()
    yield "stem", disc(1.66, 2.05, .64).edges(">Z").fillet(.23).val()
    yield "stem", disc(2.3, 1.50, .70).edges(">Z").fillet(.07).val()
    knob = box(0, 0, 3, 1.95, 1.95, 2).edges().fillet(.09)
    yield "stem", knob.rotate((0, 0, 0), (0, 0, 1), 45).val()
