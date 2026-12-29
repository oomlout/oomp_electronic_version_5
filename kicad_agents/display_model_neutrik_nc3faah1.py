"""Neutrik ST-NC3FAAH1 B. Display only. PCB at Z 3.4, panel rear at Y 0."""
PART = "electronic_connector_xlr_3_pin_female_right_angle_neutrik_nc3faah1"
PACKAGE = "neutrik_nc3faah1"
PAGE = 1
BOUNDS = [25, 26.4, 32.6]
MATERIALS = {
    "shell": ("plastic", [.016, .017, .020], .34),
    "termination": ("metal", [.72, .70, .64], .26),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    def barrel(x, z, y, end, radius):
        return cq.Workplane("XZ", origin=(x, end, z)).circle(radius).extrude(end-y)

    rim = barrel(0, 15.9, -2.7, 11.7, 10.95).cut(barrel(0, 15.9, -3, 10, 9.86))
    rim = rim.edges("<Y").fillet(.15)
    flange = barrel(0, 15.9, 0, 6.4, 12.5).cut(barrel(0, 15.9, -1, 7, 10.95))
    for s in (-1, 1):
        x, z = 9.9*s, 15.9-9.9*s
        flange = flange.union(barrel(x, z, 0, 19.5, 2.6))
        flange = flange.cut(barrel(x, z, -1, 20, 1.4))
    yield "shell", flange.val()
    yield "shell", rim.val()
    yield "shell", barrel(0, 15.9, 11.7, 18.1, 9.4).val()
    core = barrel(0, 15.9, -2.45, 10, 7.9).edges("<Y").fillet(.42)
    for x, z in ((4, 15.9), (-4, 15.9), (0, 11.9)):
        core = core.cut(barrel(x, z, -3, 9, 1.33))
        yield "termination", barrel(x, z, .8, 9, 1.3).cut(barrel(x, z, 0, 9.1, 1.04)).val()
    yield "shell", core.val()
    yield "shell", box(0, 7.2, 26.45, 5.8, 8.4, 4.5).edges("|Y").fillet(.25).val()
    yield "termination", box(0, 3.8, 28.94, 3.5, 19.4, .52).val()
    yield "termination", box(0, -6.35, 30.2, 9.8, .9, 4.8).edges("|Y").fillet(1.8).val()
    for x, y, z, word, size, role in (
        (0, -6.8, 29.93, "PUSH", 2.46, "termination"),
        (0, -2.45, 19.45, "NEUTRIK", 1.55, "shell"),
        (5.4, -2.45, 13.58, "1", 1.85, "shell"),
        (-5.4, -2.45, 13.58, "2", 1.85, "shell"),
        (-2.4, -2.45, 10.65, "3", 1.85, "shell"),
    ):
        plane = cq.Workplane("XZ", origin=(x, y, z))
        for glyph in plane.text(word, size, .1, font="Arial", kind="bold", combine=False).val().Solids():
            yield role, glyph
    for x, y in ((3.81, 3.81), (-3.81, 8.89)):
        yield "shell", box(x, y, 5.5, 3.9, 4, 4.2).val()
        yield "shell", cq.Workplane("XY", origin=(x, y, 0)).circle(.74).extrude(3.4).edges("<Z").chamfer(.15).val()
    for x, y in ((3.81, 12.7), (-3.81, 13.335), (0, 17.15)):
        yield "termination", box(x, y, 4.65, .7 if x == 0 else 1.1, .48, 9.3).edges("<Z").chamfer(.13).val()
