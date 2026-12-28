"""SparkFun COM-10442, TSD1265 illustration with unlit red lens."""
PART = "electronic_switch_tactile_through_hole_12_mm_illuminated_red_sparkfun_com_10442"
PACKAGE = "sparkfun_com_10442"
BOUNDS = [12.70, 15.1, 12.2]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.015, .015, .017], .46),
    "coating": ("plastic", [.81, .81, .80], .33),
    "lens": ("plastic", [.56, .014, .008], .24),
    "termination": ("metal", [.76, .75, .73], .27),
}


def solids():
    import cadquery as cq
    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    base = box(0, 0, 5.7, 12., 12., 3.25).edges("|Z").chamfer(1.15)
    top = box(0, 0, 8.95, 11.5, 11.5, .47).edges("|Z").chamfer(1.35)
    top = top.union(box(0, 0, 8.61, 1.8, 15.10, .81).edges("|Z").fillet(.28))
    top = top.union(cq.Workplane("XY", origin=(0,0,9.42)).circle(4.15).extrude(2.07))
    top = top.edges(">Z").fillet(.18)
    yield "coating", top.val()
    yield "lens", cq.Workplane("XY", origin=(0,0,11.49)).circle(3.5).extrude(.71).edges(">Z").fillet(.24).val()
    for s in (-1, 1):
        base = base.union(cq.Workplane("XY", origin=(0,s*4.5,5.7)).circle(.75).extrude(-1.81))
        yield "termination", box(0, s*6.75, 0, .45, .20, 8.61).val()
        for t in (-1, 1):
            rivet = cq.Workplane("XY", origin=(s*3.95,t*3.95,8.95)).circle(.63).extrude(.72)
            base = base.union(rivet.edges(">Z").fillet(.20))
            profile = [(s*x,z) for x,z in [(5.75,7.4),(5.75,5.75),(6.15,4.15),(5.75,3.04),
                       (5.95,3.04),(6.35,4.15),(5.95,5.75),(5.95,7.2)]]
            yield "termination", cq.Workplane("XZ", origin=(0,t*2.5+.275,0)).polyline(profile).close().extrude(.55).val()
    yield "ceramic", base.val()
