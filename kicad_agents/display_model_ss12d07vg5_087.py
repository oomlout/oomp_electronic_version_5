"""Shou Han HR-DR-SS12D07-00. Left detent, terminal tips at z=0."""
PART = "electronic_switch_slide_spdt_through_hole_shou_han_ss12d07vg5_087"
PACKAGE = "ss12d07vg5_087"
BOUNDS = [8.7, 4.4, 12.3]
PAGE = 1
MATERIALS = {
    "housing": ("plastic", [.25, .096, .035], .47),
    "steel": ("metal", [.65, .63, .59], .29),
    "actuator": ("plastic", [.014, .012, .015], .49),
    "termination": ("metal", [.81, .79, .74], .24),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-2., 0., 2.):
        yield "termination", box(x, 0, 0, .5, .3, 3.33).edges("|Y and <Z").fillet(.20).val()
    yield "housing", box(0, 0, 3.33, 7.9, 3.95, 1.33).val()
    shell = box(0, 0, 4.66, 8.70, 4.40, 2.64).edges("|Z").fillet(.18)
    shell = shell.edges(">Z").fillet(.16).cut(box(0, 0, 6.75, 4.12, 2.23, .9))
    for s in (-1, 1):
        wall = box(s*4.15, 0, 2.6, .40, 4.40, 2.06)
        clip = cq.Workplane("YZ", origin=(s*4.15-.2, 0, 0)).polyline([
            (-.45, 2.6), (-.60, 1.1), (-.22, .10), (.22, .10), (.60, 1.1), (.45, 2.6)
        ]).close().extrude(.40)
        shell = shell.union(wall).union(clip)
    yield "steel", shell.val()
    yield "actuator", box(0, 0, 6.75, 4.06, 2.18, .21).val()
    knob = box(-1, 0, 6.96, 2, 2, 5.34).edges("|Z").fillet(.07)
    groove = cq.Workplane("XZ", origin=(0, 1.1, 0)).polyline([
        (-1.55, 12.4), (-.45, 12.4), (-1, 11.85)
    ]).close().extrude(2.2)
    yield "actuator", knob.cut(groove).val()
