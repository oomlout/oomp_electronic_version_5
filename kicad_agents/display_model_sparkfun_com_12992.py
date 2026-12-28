"""SparkFun COM-12992, SW-033 linked drawing. Dimensions in mm."""
PART = "electronic_switch_tactile_surface_mount_sparkfun_com_12992"
PACKAGE = "sparkfun_com_12992"
BOUNDS = [9.0, 6.0, 7.0]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.019, .017, .018], .40),
    "coating": ("metal", [.46, .47, .46], .29),
    "termination": ("metal", [.74, .72, .70], .29),
    "pin_indicator": ("plastic", [.011, .011, .012], .37),
}


def solids():
    import cadquery as cq

    base = cq.Workplane("XY")
    body = base.box(6, 6, 3.03, centered=(True, True, False)).translate((0, 0, .12))
    yield "ceramic", body.edges("|Z").fillet(.22).edges(">Z").fillet(.05).val()
    plate = base.box(5.98, 5.98, .30).translate((0, 0, 3.30)).edges("|Z").fillet(.24)
    plate = plate.faces(">Z").workplane().hole(3.78)
    yield "coating", plate.edges(">Z").fillet(.035).val()
    stem = base.circle(1.75).extrude(3.85).translate((0, 0, 3.15))
    yield "pin_indicator", stem.edges(">Z").fillet(.10).val()
    for sign in (-1, 1):
        outline = [(sign * x, z) for x, z in [
            (2.95, .99), (3.49, .99), (3.88, .30), (4.5, .30),
            (4.5, 0), (3.71, 0), (3.32, .69), (2.95, .69)]]
        for row in (-1, 1):
            post = base.center(sign*2.16, row*2.16).circle(.55).extrude(.34)
            yield "pin_indicator", post.translate((0, 0, 3.41)).edges(">Z").fillet(.15).val()
            lead = cq.Workplane("XZ", origin=(0, 2.25*row + .35, 0))
            yield "termination", lead.polyline(outline).close().extrude(.70).edges("|Y").fillet(.065).val()
