"""G-Switch GT-TC054 H035 L1, common p. 1 geometry. Actuation face toward +Y."""
from types import SimpleNamespace


def order(force):
    if force not in ("a", "b"):
        raise ValueError("Unreviewed operating force")
    package = f"gt_tc054{force}_h035_l1"
    return SimpleNamespace(
        __file__=__file__, PART="electronic_switch_tactile_surface_mount_g_switch_" + package,
        PACKAGE=package, PAGE=1, BOUNDS=[7.8, 3.8, 4.2], solids=solids,
        MATERIALS={"ceramic": ("plastic", [.82, .79, .70], .34),
                   "stem": ("plastic", [.013, .013, .015], .32),
                   "termination": ("metal", [.78, .77, .74], .245)})


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Origin at the midpoint of the two locators. Board surface Z=0.
    base = box(0, -.35, .10, 7, 2.30, 3.40).edges("|Z").fillet(.09)
    base = base.cut(box(0, .79, 1.00, 3.18, .68, 1.70))
    yield "ceramic", base.val()
    cover = box(0, .90, 0, 7.8, .20, 3.45).edges("|Y").fillet(.11)
    cover = cover.cut(box(0, .9, .98, 3.18, .5, 1.74))
    cover = cover.cut(box(0, .9, -.01, 6.1, .5, .32))
    for side in (-1, 1):
        x = side * 2.60
        cover = cover.cut(box(x, .9, .96, 1.04, .6, 1.78).edges("|Y").fillet(.40))
        yield "ceramic", box(x, .89, 1.01, .94, .30, 1.68).edges("|Y").fillet(.37).val()
        yield "termination", box(side * 3.80, .52, 0, .20, .96, .93).val()
        yield "termination", box(side * 2.10, -1.35, 0, .60, .90, .18).val()
        yield "termination", box(side * 2.10, -1.53, .14, .60, .17, .74).val()
        peg = cq.Workplane("XY", origin=(side * 1.15, 0, -.70)).circle(.35).extrude(.82)
        yield "ceramic", peg.edges("<Z").fillet(.17).val()
    yield "termination", cover.val()
    yield "stem", box(0, 1.22, 1.15, 2.90, 1.56, 1.40).edges().fillet(.09).val()
