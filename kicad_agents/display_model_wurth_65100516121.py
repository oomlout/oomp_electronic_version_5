"""Würth WR-COM 65100516121, drawing p. 1. Peg line at y=0, port towards -Y."""
PART = "electronic_connector_mini_usb_surface_mount_5_pin_right_angle_wurth_elektronik_65100516121"
PACKAGE = "wurth_65100516121"
BOUNDS = [9.6, 9.25, 4.9]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.012, .012, .014], .23),
    "pin_indicator": ("metal", [.98, .68, .26], .19),
    "termination": ("metal", [.60, .61, .62], .22),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    def section(profile, radius):
        return (cq.Workplane("XZ", origin=(0, 3.35, 0)).polyline(profile).close()
                .extrude(9.25).edges("|Y").fillet(radius))

    # The stepped mouth follows the front elevation. Spring reliefs and
    # the formed-metal seam illustrate the top view, not a tooling drawing.
    outer = [(-3.85, 3.9), (3.85, 3.9), (3.85, 2.07), (3.335, 1.27),
             (3.335, 0), (-3.335, 0), (-3.335, 1.27), (-3.85, 2.07)]
    inner = [(-3.45, 3.5), (3.45, 3.5), (3.45, 2.20), (2.935, 1.40),
             (2.935, .4), (-2.935, .4), (-2.935, 1.40), (-3.45, 2.20)]
    shell = section(outer, .28).cut(section(inner, .12))
    for side in (-1, 1):
        for dx in (-.41, .41):
            shell = shell.cut(box(side * 2.26 + dx, -3.01, 3.7, .14, 3.12, 1))
        shell = shell.cut(box(side * 2.26, -1.52, 3.7, .82, .14, 1))
    shell = shell.cut(box(0, -3.22, 3.7, 1.42, 2.72, 1))
    shell = shell.cut(box(0, 1.95, 3.7, 4.22, .43, 1))
    shell = shell.cut(box(0, -1.28, .19, .05, 9.36, .54))
    yield "termination", shell.val()
    yield "ceramic", box(0, 1.84, 1.96, 5.84, 2.82, 3.1).edges("|Y").fillet(.12).val()
    yield "ceramic", box(0, -2.25, 2.04, 4.53, 5.45, 1.45).edges("|Y").chamfer(.19).val()
    for i in range(-2, 3):
        x = i * .8
        yield "pin_indicator", box(x, -2.28, 1.32, .35, 5.35, .13).edges("|Y").fillet(.04).val()
        yield "termination", box(x, 2.64, .08, .4, 1.30, .16).val()
    for side in (-1, 1):
        yield "ceramic", (cq.Workplane("XY", origin=(side * 2.2, 0, -1)).circle(.4)
                          .extrude(1.04).edges("<Z").chamfer(.09).val())
        for y in (-2.9, 2.6):
            foot = box(side * 4.125, y, .19, 1.35, 1.5, .38)
            web = box(side * 3.65, y, 1.19, .4, 1.5, 2.28)
            yield "termination", foot.union(web).edges("|Y").fillet(.078).val()
