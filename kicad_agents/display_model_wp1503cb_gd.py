"""Kingbright DSAF2061 p. 1. LED faces -Y, minimum-length leads on the origin line."""
PART = "electronic_led_5_mm_green_right_angle_diffused_kingbright_wp1503cb_gd"
PACKAGE = "wp1503cb_gd"
PAGE = 1
BOUNDS = [6., 13.2, 9.5]
MATERIALS = {"ceramic": ("plastic", [.019, .019, .021], .43),
             "coating": ("lens", [.049, .48, .145], .29),
             "termination": ("metal", [.65, .65, .63], .34)}


def solids():
    import cadquery as cq

    profile = [(-5.75, 0), (3.45, 0), (3.45, 1.7), (-.55, 5.7),
               (-.55, 6), (-5.75, 6)]
    case = (cq.Workplane("YZ", origin=(-3, 0, 0)).polyline(profile).close()
            .extrude(6).edges("|X").fillet(.065))
    for x in (-1.27, 1.27):
        case = case.cut(cq.Workplane("XY", origin=(x, 1.73, 2)).box(.86, 4.54, 6.2))
        lead = (cq.Workplane("XY", origin=(x, 0, -.25)).box(.50, .50, 6.5)
                .edges("|Z").fillet(.035))
        arm = cq.Workplane("XY", origin=(x, -.55, 3)).box(.50, 1.6, .50)
        yield "termination", lead.union(arm).val()
    bore = cq.Workplane("XZ", origin=(0, -4.88, 3)).circle(2.57).extrude(1)
    yield "ceramic", case.cut(bore).val()
    stem = cq.Workplane("XZ", origin=(0, -4.88, 3)).circle(2.5).extrude(2.37)
    cap = cq.Solid.makeSphere(2.5, (0, -7.25, 3), (0, -1, 0), 0, 90)
    yield "coating", stem.union(cap).val()
