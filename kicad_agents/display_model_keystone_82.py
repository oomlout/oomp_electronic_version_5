"""Keystone 82 rev N, two opposed spring-steel clips at AAA spacing."""
PART = "electronic_battery_holder_aaa_through_hole_clip_pair_keystone_electronics_82"
PACKAGE = "keystone_82_pair"
BOUNDS = [46.372, 10.50, 17.28]
PAGE = 1
MATERIALS = {"termination": ("metal", [.40, .39, .36], .36)}


def clip(cq):
    # X runs from the inner foot to the battery end stop.
    yield cq.Workplane("XY", origin=(4.735, 0, .125)).box(9.47, 7.52, .25).val()
    for x, sign in ((0., 1.), (7.62, -1.)):
        tail = [(0., 0.), (.78, -1.78), (-.04, -3.94), (-.31, -3.94),
                (.50, -1.78), (-.26, 0.)]
        yield (cq.Workplane("XZ", origin=(0, .785, 0))
               .polyline([(x+sign*u, z) for u,z in tail]).close().extrude(1.57)
               .edges("|X and <Z").fillet(.59).val())
    # Approximate the spring flare with tangent arcs.
    arm = (cq.Workplane("YZ").moveTo(3.51, .22).lineTo(3.51, 3.1)
           .threePointArc((4.99173, 7.2), (3.47, 10.71))
           .threePointArc((3.19, 11.37), (4.30, 12.30)).lineTo(4.45, 12.08)
           .threePointArc((3.44, 11.35), (3.66, 10.87))
           .threePointArc((5.24173, 7.20), (3.76, 3.02)).lineTo(3.76, .22)
           .close().extrude(6.35))
    yield arm.val()
    yield arm.mirror("XZ").val()
    wall = (cq.Workplane("XZ", origin=(0, 3.175, 0))
            .polyline([(9.22,.24),(9.47,.24),(8.45,10.81),(9.46,13.23),
                       (9.23,13.34),(8.2,10.85)]).close().extrude(6.35))
    hole = cq.Workplane("YZ", origin=(7., -1.55, 2.98)).circle(.785).extrude(3.)
    yield wall.cut(hole).val()
    yield (cq.Workplane("YZ", origin=(7.59, 0., 7.11)).circle(.48)
           .workplane(offset=.4).circle(1.45).workplane(offset=.85).circle(1.905)
           .loft().val())


def solids():
    import cadquery as cq

    for piece in clip(cq):
        item = piece.translate((13.716, 0, 0))
        yield "termination", item
        yield "termination", item.rotate((0,0,0), (0,0,1), 180)
