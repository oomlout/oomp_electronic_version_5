"""C&K PTS645V, THT view page 3, option 58 page 4. Actuator faces +Y."""
PART = "electronic_switch_tactile_through_hole_ck_pts645vh58_2_lfs"
PACKAGE = "pts645vh58_2_lfs"
PAGE = 3
BOUNDS = [8.5, 10., 11.1]
MATERIALS = {"coating": ("plastic", [.016, .014, .017], .52),
             "actuator": ("plastic", [.048, .041, .044], .45),
             "termination": ("metal", [.69, .67, .64], .34),
             "frame": ("metal", [.58, .57, .55], .33)}


def solids():
    import cadquery as cq

    def face(x, y, z, radius, depth):
        return cq.Workplane("XZ", origin=(x, y, z)).circle(radius).extrude(depth)

    yield "coating", (cq.Workplane("XY", origin=(0, .65, 4.05)).box(6., 3.46, 6.)
                      .edges("|Y").fillet(.28).val())
    plate = cq.Workplane("XY", origin=(0, 2.5, 4.05)).box(7.1, .24, 6.2)
    plate = plate.edges("|Y").fillet(.18).cut(face(0, 2.72, 4.05, 1.87, .5))
    for x in (-2.25, 2.25):
        for z in (1.82, 6.28):
            plate = plate.cut(face(x, 2.72, z, .62, .5))
            yield "coating", face(x, 2.86, z, .60, .52).edges(">Y").fillet(.18).val()
        yield "termination", (cq.Workplane("XY", origin=(x, 0, -3.3))
                              .rect(.7, .3).extrude(4.4).edges("<Z and |Y").fillet(.28).val())
    yield "frame", plate.val()
    yield "actuator", (face(0, 5.8, 4.05, 1.75, 3.48)
                       .edges(">Y").fillet(.12).val())
    yield "frame", cq.Workplane("XY", origin=(0, -.82, 7.10)).box(7.5, 6.54, .10).val()
    for sign in (-1, 1):
        side = [(2.45, 7.15), (-3.07, 7.15), (-4.2, 3.00), (-4.2, 0.),
                (-2.1, 0.), (-1.7, .50), (.72, .50), (.72, 1.04),
                (-1.2, 2.54), (-1.2, 4.05), (2.45, 4.05)]
        yield "frame", (cq.Workplane("YZ", origin=(3.45*sign, 0, 0))
                        .polyline(side).close().extrude(.30*sign).val())
        hook = [(3.35, .25), (3.65, .25), (3.65, -.87), (4.25, -2.04),
                (3.65, -3.18), (3.65, -3.95), (3.35, -3.95), (3.35, -3.10),
                (3.91, -2.04), (3.35, -.94)]
        yield "frame", (cq.Workplane("XZ", origin=(0, -2.05, 0))
                        .polyline([(x*sign, z) for x, z in hook]).close().extrude(1.).val())
