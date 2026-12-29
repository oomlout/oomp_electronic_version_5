"""PJ-202A p. 2. Open end at negative X. Board plane Z = 0."""
PART = "electronic_connector_dc_power_jack_through_hole_right_angle_same_sky_pj_202a"
PACKAGE = "pj_202a"
BOUNDS = [14.4, 9.35, 14.5]
PAGE = 2
STUDIO_TURN = True  # Entry at negative X.
MATERIALS = {
    "ceramic": ("plastic", [.012, .012, .014], .26),
    "termination": ("metal", [.74, .75, .74], .18),
    "nickel": ("metal", [.63, .62, .60], .22),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def axial(x, r, length):
        return cq.Workplane("YZ", origin=(x, 0, 6.5)).circle(r).extrude(length)

    # Local X starts at the mouth. The section and face drawing show a stepped
    # rectangular lower body, an arched cover and a projecting collar.
    face = box(1.75, 0, 0, 3.5, 9., 11.).edges("|X").fillet(.12)
    face = face.cut(box(1.75, 0, 9.5, 1.5, 9.2, 1.75))
    base = box(8.95, 0, .10, 10.50, 9., 6.40)
    crown = axial(3.5, 4., 10.25).intersect(box(8.5, 0, 6.45, 11, 9, 4.1))
    body = face.union(base).union(crown).cut(axial(-.1, 3.25, 9.10))
    yield "ceramic", body.translate((-7.2, 0, 0)).val()
    centre = axial(1., 1., 9.5).edges("<X").fillet(.92)
    yield "nickel", centre.translate((-7.2, 0, 0)).val()
    yield "termination", axial(13.7, 1.5, .7).translate((-7.2, 0, 0)).val()
    # Bowed sleeve spring visible inside the opening.
    profile = [(1.0, 3.05), (2.5, 3.10), (5.8, 4.35), (8.5, 3.4),
               (9.6, 3.5), (9.6, 3.25), (8.5, 3.15), (5.8, 4.1), (2.5, 2.85), (1., 2.8)]
    yield "termination", (cq.Workplane("XZ", origin=(-7.2, .90, 0))
                          .polyline(profile).close().extrude(1.8).val())
    # Kinked retention blades, one wider on the centre contact.
    for x, width, tilt in ((6.50, 3., -.42), (.50, 2.5, .42)):
        path = [(x-.125, .20), (x+tilt-.125, -1.98), (x-.125, -3.50),
                (x+.125, -3.50), (x+tilt+.125, -1.98), (x+.125, .20)]
        yield "termination", (cq.Workplane("XZ", origin=(0, width/2, 0))
                              .polyline(path).close().extrude(width).val())
    # Side lug with a pierced, round end.
    tab = box(3.5, -4.70, -2.25, 2.50, .30, 6.45)
    end = cq.Workplane("XZ", origin=(3.5, -4.55, -2.25)).circle(1.25).extrude(.30)
    hole = cq.Workplane("XZ", origin=(3.5, -4.50, -2.25)).circle(.75).extrude(.45)
    yield "termination", tab.union(end).cut(hole).val()
    yield "termination", box(3.5, -4.47, 2.35, 2.5, .32, 1.85).val()
