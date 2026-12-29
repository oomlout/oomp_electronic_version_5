"""SDS-50J, right-angle socket. Mating face toward -Y, earth tabs in front."""
PART = "electronic_connector_din_5_pin_180_degree_through_hole_right_angle_same_sky_sds_50j"
PACKAGE = "same_sky_sds_50j"
BOUNDS = [20., 15.8, 24.6]
PAGE = 3
MATERIALS = {
    "coating": ("plastic", [.021, .022, .024], .43),
    "insert": ("plastic", [.037, .038, .041], .49),
    "termination": ("metal", [.74, .72, .70], .31),
}


def solids():
    import cadquery as cq
    from math import radians, sin, cos

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def cyl(x, y, z, r, d):
        return cq.Workplane("XZ", origin=(x, y, z)).circle(r).extrude(-d)

    face = box(0, -7, 3.5, 20, 1.8, 21.1).edges("|Y").fillet(.15)
    back = box(0, -.98, 3.5, 19.5, 10.24, 8).union(cyl(0, -6.1, 13.5, 8, 10.24))
    body = face.union(back).cut(cyl(0, -8, 13.5, 6.25, 9))
    for a in [90, 205, 335]:
        x, z = 9.5*cos(radians(a)), 13.5 + 9.5*sin(radians(a))
        body = body.cut(cyl(x, -8, z, .8, 6.1))
    yield "coating", body.val()
    yield "insert", box(0, 4.89, 4.2, 18, 1.5, 9.27).union(cyl(0, 4.14, 13.5, 7.95, 1.5)).val()

    insert = cyl(0, -7.75, 13.5, 4.95, 8.75).cut(box(0, -3.5, 17.32, 2, 9, 2))
    for a in [0, 45, 90, 135, 180]:
        x, z = 3.5*cos(radians(a)), 13.5 - 3.5*sin(radians(a))
        insert = insert.cut(cyl(x, -8, z, .767, 8.6))
        yield "termination", cyl(x, -7.2, z, .76, 7.7).cut(cyl(x, -7.3, z, .69, 7.5)).val()
    yield "insert", insert.val()
    yield "termination", box(0, -6.55, 4.6, 5.5, 2.7, .5).val()
    for x in [-2.5, 2.5]:
        yield "termination", box(x, -5.4, 0, .5, .8, 4.6).edges("<Z").chamfer(.15).val()
    for x, y in [(-7.5, 4.6), (0, 4.6), (7.5, 4.6), (-5, 7.1), (5, 7.1)]:
        yield "termination", box(x, y, 0, .44, .76, 10.6).union(
            box(x, (y+4.75)/2, 10.6, .44, y-3.15, .5)).val()
    for x in [-7.5, 7.5]:
        yield "coating", cq.Workplane("XY", origin=(x, -.4, 1.75)).circle(1.1).extrude(1.75).val()
