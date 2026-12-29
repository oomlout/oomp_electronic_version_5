"""HARTING 100689697 rev N, opening toward -Y and board edge at Y=0."""
PART = "electronic_connector_single_pair_ethernet_t1_industrial_2_pin_right_angle_ip20_harting_09452812810"
PACKAGE = "t1_industrial_ah"
# Rear shell tails extend 0.10 mm beyond the 14.90 mm housing.
BOUNDS = [9.2, 15., 8.6]
PAGE = 1
MATERIALS = {"termination": ("metal", [.62, .62, .61], .285),
             "coating": ("plastic", [.018, .017, .022], .38),
             "legend": ("metal", [.13, .12, .11], .4)}


def solids():
    import cadquery as cq

    def block(x, y, z, dx, dy, dz):
        return cq.Workplane("XY").box(dx, dy, dz).translate((x, y, z))

    def mouth(x):
        return cq.Workplane("XZ", origin=(x, -3.9, 2.36))

    body = block(0, 4.1, 2.33, 6.34, 13.88, 4.13).edges("|Y").fillet(.93)
    cover = block(0, 4.12, 2.7, 7.5, 14.1, 5.4).edges("|Y").fillet(1.15)
    cover = cover.union(block(0, 3.72, 5.29, 3.26, 14.9, 1.62).edges("|Y").fillet(.42))
    cover = cover.cut(block(0, -1.6, 5.9, 2.14, 1.55, 1.82))
    cover = cover.cut(block(0, .85, 2.35, 6.52, 9.4, 4.3).edges("|Y").fillet(.98))
    for s in (-1, 1):
        body = body.cut(mouth(1.4*s).circle(1.14).extrude(-8))
        ferrule = mouth(1.4*s).workplane(offset=-1.4).circle(.67).circle(.46).extrude(-4)
        yield "termination", ferrule.val()
        for x, y, w, d, h in [(1.4, 8.52, .6, .2, 2.1),
                               (3.8, 11.12, .7, .3, 2.5),
                               (4.45, 1.37, .3, .7, 2.5)]:
            tail = block(s*x, y, (1-h)/2, w, d, 1+h).edges("<Z").chamfer(.08)
            yield "termination", tail.val()
        wing = block(4.15*s, -.94, 2.26, .9, 5.58, 4.52).edges("|Z").fillet(.38)
        wing = wing.union(block(4.15*s, -2.24, -.125, .74, 2.22, .35))
        cover = cover.union(wing).union(block(3.72*s, 9.67, 2.1, .65, 3, 3.5))
        cover = cover.cut(block(3.94*s, 9.51, 2.6, .58, 1.2, 1.85))
        cover = cover.cut(block(3.7*s, 5.85, 2.4, .47, .6, 1.32))
    yield "termination", cover.val()
    yield "coating", body.val()
    face = cq.Workplane("XY", origin=(0, .83, 6.096)).transformed(rotate=(0, 0, 90))
    stamp = face.text("HARTING", .48, .004, font="Arial", kind="bold", combine=False)
    for glyph in stamp.val().Solids():
        yield "legend", glyph
