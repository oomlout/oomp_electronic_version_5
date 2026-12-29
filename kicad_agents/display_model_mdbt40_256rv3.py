"""Raytac A17 p6 and pp16–17. Chip antenna and single yellow RV3 dot."""
PART = "electronic_module_bluetooth_low_energy_nrf51822_raytac_mdbt40_256rv3"
PACKAGE = "mdbt40_256rv3"
PAGE = 17
BOUNDS = [10., 18., 3.]
MARKING = dict(policy="verified_literal", text="Raytac Corporation\nFCC ID: SH6MDBT40\nIC: 8017A-MDBT40\nCMIIT ID: 2015DJ2435\nModel No.: MDBT40",
               maximum_width_mm=9.2, maximum_height_mm=5.5,
               rotation_degrees=270, physical_aspect=True)
INK = ("plastic", [.92, .92, .89], .53)
MATERIALS = {
    "pcb": ("plastic", [.37, .017, .012], .42),
    "coating": ("metal", [.43, .41, .37], .39),
    "ceramic": ("plastic", [.73, .69, .60], .35),
    "termination": ("metal", [.65, .54, .33], .34),
    "indicator": ("plastic", [.99, .83, .01], .50),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    board = box(0, 0, .025, 10, 18, .95)
    points = [(5., 4.-.7*i) for i in range(17)]
    points.extend((-5., 4.-.7*i) for i in (0, 1, *range(7, 17)))
    points.extend((.7*i, -9.) for i in range(-6, 7))
    holes = cq.Workplane("XY").pushPoints(points).circle(.14).extrude(1.1)
    via = cq.Workplane("XY", origin=(4, 7.25, 0)).circle(.42).extrude(1.1)
    yield "pcb", board.cut(holes).cut(via).val()
    for x, y in points:
        side = y != -9.
        dx = (-.55 if x > 0 else .55) if side else 0
        dy = 0 if side else .55
        w, d = (1.1, .40) if side else (.40, 1.1)
        hole = cq.Workplane("XY", origin=(x, y, 0)).circle(.115).extrude(1.1)
        copper = box(x+dx, y+dy, 0, w, d, 1).cut(hole)
        core = box(x+dx, y+dy, .025, w+.1, d+.1, .95)
        core = core.cut(cq.Workplane("XY", origin=(x, y, 0)).circle(.14).extrude(1.1))
        yield "termination", copper.cut(core).val()
    yield "coating", box(0, -1.3, .975, 8.2, 13.6, 1.52).edges("|Z").fillet(.19).edges(">Z").fillet(.15).val()
    yield "indicator", cq.Workplane("XY", origin=(3.19, -7.09, 2.495)).circle(.39).extrude(.01).val()
    yield "ceramic", box(-.8, 7.46, .975, 5.9, 1.7, 2.025).edges("|Z").fillet(.055).val()
    for x in (-4.03, 2.43):
        yield "termination", box(x, 7.46, .975, .56, 1.7, 2.025).val()
