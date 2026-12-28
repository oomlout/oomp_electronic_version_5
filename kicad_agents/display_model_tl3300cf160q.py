"""E-Switch TL3300CF160Q. N301102 revision A, contacts 1 and 2 at rear."""
PART = "electronic_switch_tactile_surface_mount_e_switch_tl3300cf160q"
PACKAGE = "tl3300cf160q"
BOUNDS = [15., 12., 8.5]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.022, .020, .019], .41),
    "coating": ("metal", [.53, .51, .48], .31),
    "termination": ("metal", [.74, .72, .70], .29),
    "button": ("plastic", [.29, .134, .041], .38),
}


def solids():
    import cadquery as cq

    base = cq.Workplane("XY")
    body = base.box(12, 12, 2.95).translate((0, 0, 1.825))
    yield "ceramic", body.edges("|Z").chamfer(1.13).edges(">Z").fillet(.08).val()
    lid = base.box(11.94, 11.94, .24).translate((0, 0, 3.38)).edges("|Z").chamfer(1.18)
    lid = lid.faces(">Z").workplane().hole(7.53)
    yield "coating", lid.edges(">Z").fillet(.045).val()
    stem = base.circle(3.55).extrude(5.20).translate((0, 0, 3.30))
    yield "button", stem.edges(">Z").fillet(.11).val()
    for side in (-1, 1):
        outline = [(side * x, z) for x, z in [
            (5.95, 1.30), (6.58, 1.30), (7.02, .30), (7.5, .30),
            (7.5, 0), (6.83, 0), (6.39, 1.), (5.95, 1.)]]
        for row in (-1, 1):
            post = base.center(side*4.1, row*4.1).circle(.89).extrude(.47)
            yield "ceramic", post.translate((0, 0, 3.49)).edges(">Z").fillet(.18).val()
            lead = cq.Workplane("XZ", origin=(0, 2.5*row + .50, 0))
            yield "termination", lead.polyline(outline).close().extrude(1.).edges("|Y").fillet(.066).val()
