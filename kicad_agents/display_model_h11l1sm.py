"""onsemi H11L1SM. Case 646BY nominal package and representative lead bends."""
PART = "electronic_ic_optocoupler_schmitt_trigger_smdip_6_onsemi_h11l1sm"
PACKAGE = "smdip_6_646by"
BOUNDS = [9.17, 8.51, 4.]
PAGE = 1
MARKING = dict(policy="verified_literal", text="H11L1", rotation_degrees=270,
               maximum_width_mm=2.55, maximum_height_mm=.64,
               offset_x_mm=-.4, offset_y_mm=-2.38, physical_aspect=True)
INK = ("plastic", [.57, .56, .54], .45)
MATERIALS = {
    "coating": ("plastic", [.021, .020, .023], .47),
    "termination": ("metal", [.73, .71, .67], .32),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq
    body = cq.Workplane("XY", origin=(0, 0, .6)).rect(6.35, 8.51).extrude(3.4)
    body = body.edges("|Z").fillet(.18).edges(">Z or <Z").chamfer(.12)
    dot = cq.Workplane("XY", origin=(-2., 3., 3.98)).circle(.36).extrude(.02)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
    section = [(3.175, 2.5), (3.95, 2.5), (4.2, .25), (4.585, .25),
               (4.585, 0), (3.98, 0), (3.73, 2.25), (3.175, 2.25)]
    for side in (-1, 1):
        for y in (-2.54, 0., 2.54):
            leg = cq.Workplane("XZ", origin=(0, y + .23, 0)).polyline(
                [(side * x, z) for x, z in section]).close().extrude(.46)
            shoulder = cq.Workplane("XY", origin=(side * 3.45, y, 2.25)).rect(.55, .92).extrude(.25)
            yield "termination", leg.union(shoulder).val()
