"""NorComp 182-009-113R561. Board lock centreline at Y=0, face towards -Y."""
PART = "electronic_connector_d_sub_de9_through_hole_right_angle_9_pin_plug_gold_norcomp_182_009_113r561"
PACKAGE = "norcomp_182_009_113r561"
BOUNDS = [30.8, 18.5, 15.73]
PAGE = 1
MATERIALS = {"termination": ("metal", [.66, .66, .64], .25),
             "ceramic": ("plastic", [.019, .018, .017], .36),
             "pin_indicator": ("metal", [.92, .57, .15], .23)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    def face(x, y, z):
        return cq.Workplane("XZ", origin=(x, y, z))

    def shield(y, inset, depth):
        a, b = 8.46 - inset, 7.0 - inset
        lo, hi = 1.70 + inset, 10.85 - inset
        return (face(0, y, 0).polyline([(-a, hi), (a, hi), (b, lo), (-b, lo)])
                .close().extrude(depth).edges("|Y").fillet(1.32 - inset))

    flange = box(0, -9.16, 6.275, 30.8, .68, 12.55).edges("|Y").fillet(.85)
    yield "termination", flange.edges("<Y").fillet(.11).val()
    rim = shield(-9.50, 0, 6.).cut(shield(-9.4, .30, 6.3))
    yield "termination", rim.edges("<Y").fillet(.105).val()
    yield "ceramic", shield(-9.5, .31, 1.12).val()
    body = box(0, -2.91, 6.08, 18.06, 11.82, 11.92).edges("|Z").fillet(.6)
    yield "ceramic", body.edges(">Z").fillet(.4).val()
    for side in (-1, 1):
        x = side * 12.495
        nut = face(x, -9.5, 6.275).polygon(6, 4.8, circumscribed=True).extrude(4.8)
        nut = nut.faces("<Y").edges().chamfer(.27)
        bore = face(x, -9.4, 6.275).circle(1.15).extrude(5.2)
        yield "termination", nut.cut(bore).edges("<Y").fillet(.07).val()
        yield "termination", box(x, -8.37, 4.43, 5.34, .90, 8.86).val()
        yield "termination", box(x, -2.47, .46, 5.34, 10.90, .92).edges("|Z").fillet(.36).val()
        yield "termination", cq.Workplane("XY", origin=(x, 0, .92)).circle(1.96).extrude(.65).val()
        for sign in (-1, 1):
            clip = [(x + sign*u, z) for u, z in [(.35, .2), (1.25, .2), (1.25, -.88),
                    (1.72, -1.89), (.84, -3.12), (.35, -3.12)]]
            yield "termination", face(0, .36, 0).polyline(clip).close().extrude(.72).val()
    for count, y, z in [(5, 1.42, 7.695), (4, -1.42, 4.855)]:
        for i in range(count):
            x = 2.77 * (i - (count - 1) / 2)
            post = face(x, -10.62, z).circle(.50).extrude(4.36).edges("<Y").fillet(.38)
            yield "pin_indicator", post.val()
            tail = box(x, y, -1.49, .64, .64, 3.38).faces("<Z").edges().chamfer(.10)
            yield "termination", tail.val()
