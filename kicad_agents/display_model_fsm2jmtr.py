"""TE Alcoswitch FSM2JMTR, silver finish 147873-1, released position."""
PART = "electronic_switch_tactile_surface_mount_te_connectivity_fsm2jmtr"
PACKAGE = "fsm2jmtr"
BOUNDS = [6.8, 3.5, 5.]
PAGE = 1
MATERIALS = {
    "housing": ("plastic", [.068, .031, .014], .46),
    "steel": ("metal", [.65, .64, .62], .33),
    "actuator": ("plastic", [.012, .012, .013], .51),
    "termination": ("metal", [.86, .83, .78], .27),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    shell = box(0, 0, .07, 6, 3.5, 3.23).edges("|Z").fillet(.50)
    shell = shell.cut(box(0, 0, -.05, 6.2, 2.36, .47))
    yield "housing", shell.val()
    cap = box(0, 0, 3.30, 6, 3.5, .20).edges("|Z").fillet(.50)
    cap = cap.cut(box(0, 0, 3.20, 3.21, 1.80, .5).edges("|Z").fillet(.24))
    for s in (-1, 1):
        cap = cap.cut(box(2.89*s, 0, 3.2, 1.21, 2.1, .59).edges("|Z").fillet(.24))
        tab = box(2.65*s, 0, 3.3, .70, 2.08, .58).edges("|Z").fillet(.22)
        yield "housing", tab.edges(">Z").fillet(.08).val()
        leg = box(s*2.35, 0, 0, 2.1, 1, .18)
        leg = leg.union(box(s*3.31, 0, 0, .18, 1, 1.20))
        leg = leg.union(box(s*3.12, 0, 1.02, .56, 1, .18))
        yield "termination", leg.edges("|Y").edges(">X" if s > 0 else "<X").fillet(.147).val()
    yield "steel", cap.edges(">Z").fillet(.023).val()
    yield "actuator", box(0, 0, 3.24, 3, 1.50, 1.76).edges("|Z").fillet(.20).edges(">Z").fillet(.20).val()
