"""On Shine IL-1305, top view, neutral position. PCB surface Z=0."""
PART = "electronic_switch_navigation_surface_mount_3_way_on_shine_il_1305"
PACKAGE = "il_1305"
BOUNDS = [14.9, 11.8, 2.9]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.011, .01, .013], .41),
             "termination": ("metal", [.73, .68, .60], .27),
             "cap": ("metal", [.6, .57, .55], .37)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    profile = [(-5.8, -4.1), (5.8, -4.1), (5.8, 1.82), (2.1, 4.32),
               (.94, 4.66), (-.94, 4.66), (-2.1, 4.32), (-5.8, 1.82)]
    for role, z, h in (("coating", .08, 1.96), ("cap", 2.04, .26)):
        case = cq.Workplane("XY", origin=(0, 0, z)).polyline(profile).close().extrude(h)
        case = case.edges("|Z").fillet(.23)
        if role == "cap":
            rib = [(-3.3, 2.37), (-1.1, 3.78), (1.1, 3.78), (3.3, 2.37),
                   (3.1, 2.04), (.9, 3.35), (-.9, 3.35), (-3.1, 2.04)]
            case = case.cut(cq.Workplane("XY", origin=(0, 0, 2.22)).polyline(rib).close().extrude(.2))
        yield role, case.val()
    for x in (-2.5, 0, 2.5):
        yield "termination", box(x, -3.6, .07, 1.5, 1., .14).val()
    for s in (-1, 1):
        post = cq.Workplane("XY", origin=(s*2.5, 0, -.6)).circle(.5).extrude(.72)
        yield "coating", post.edges("<Z").chamfer(.08).val()
        yield "termination", box(s*5.28, 1.05, .07, 1.04, 1.1, .14).val()
        for y in (-3.34, -.43):
            yield "cap", box(s*5.8, y, 1.37, .2, .82, 1.7).val()
    # Curved thumb lever and its recessed central push link.
    lever = (cq.Workplane("XY", origin=(0, 0, .25)).moveTo(-7.45, .94)
             .threePointArc((0, 7.47), (7.45, .94)).lineTo(6.61, .94)
             .threePointArc((0, 6.39), (-6.61, .94)).close().extrude(1.8))
    yield "coating", lever.edges(">Z").fillet(.1).val()
    yield "coating", box(0, 5.46, 1.15, 3.3, 2.24, 1.6).edges("|Z").fillet(.21).val()
    yield "coating", box(0, 7.45, 1.15, 1.82, .5, 1.8).edges("|Z").fillet(.14).val()
    for s in (-1, 1):
        for a in range(10, 76, 5):
            grip = box(0, 7.37, 1.15, .29, .46, 1.64).edges("|Z").fillet(.095)
            yield "coating", grip.rotate((0, 0, 0), (0, 0, 1), a*s).val()
