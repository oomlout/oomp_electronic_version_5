"""Neutrik ST-NC3MAAH-1 B. Display only. PCB at Z 3.5, panel rear at Y 0."""
PART = "electronic_connector_xlr_3_pin_male_right_angle_neutrik_nc3maah_1"
PACKAGE = "neutrik_nc3maah_1"
PAGE = 1
BOUNDS = [25.3, 21.2, 28.8]
MATERIALS = {
    "shell": ("plastic", [.016, .017, .020], .34),
    "pin": ("metal", [.84, .54, .16], .24),
    "termination": ("metal", [.72, .70, .64], .26),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    def barrel(x, z, y, end, radius):
        return cq.Workplane("XZ", origin=(x, end, z)).circle(radius).extrude(end-y)

    rim = barrel(0, 16., -2.7, 11.8, 10.95).cut(barrel(0, 16., -3, 10, 8.04))
    rim = rim.cut(box(0, 3.4, 24., 4.6, 13, 1.15)).edges("<Y").fillet(.15)
    yield "shell", rim.val()
    for s, r in ((-1, 2.9), (1, 2.6)):
        x, z = 9.9*s, 16.-9.9*s
        boss = barrel(x, z, 0, 6., r)
        bridge = box(8.25*s, 3., 16.-8.25*s, 5.05, 6., 5.05)
        ear = boss.union(bridge).cut(barrel(0, 16., -1, 7., 10.95))
        yield "shell", ear.cut(barrel(x, z, -1, 7., 1.42)).val()
    yield "shell", barrel(0, 16., 11.8, 16.2, 7.3).val()
    yield "termination", box(-.6, 3.8, 8.38, 1.8, 12., .42).val()
    for x, z in ((-4, 16.), (4, 16.), (0, 12.)):
        yield "pin", barrel(x, z, -1.9, 10., 1.17).edges("<Y").fillet(1.08).val()
        yield "termination", barrel(x, z, 16.2, 18.5, .72).val()
        yield "termination", box(x*.9525, 17.78, z/2, .74 if x == 0 else 1.13,
                                 .6, z).edges("<Z").chamfer(.14).val()
    for x, z, word, size in ((0, 18.8, "NEUTRIK", 1.56), (-4, 13.68, "1", 1.78),
                             (4, 13.68, "2", 1.78), (0, 15., "3", 1.78)):
        plane = cq.Workplane("XZ", origin=(x, 10., z))
        for glyph in plane.text(word, size, .1, font="Arial", kind="bold", combine=False).val().Solids():
            yield "shell", glyph
    for x, y in ((3.81, 3.81), (-3.81, 8.89)):
        support = box(x, y, 5.65, 4.5, 5., 4.3).cut(barrel(0, 16., 0, 12., 10.95))
        yield "shell", support.val()
        yield "shell", cq.Workplane("XY", origin=(x, y, .4)).circle(.74).extrude(3.1).edges("<Z").chamfer(.15).val()
