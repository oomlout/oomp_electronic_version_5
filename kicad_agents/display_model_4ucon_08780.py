"""4UCON 08780 C3. Housing front X=0, board at Z=0, plug enters from left."""
PART = "electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_4ucon_08780"
PACKAGE = "08780"
BOUNDS = [14.3, 12, 8.5]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.018, .018, .021], .4),
             "termination": ("metal", [.68, .66, .61], .24),
             "pin_indicator": ("metal", [.50, .49, .47], .36)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    def axis(x):
        return cq.Workplane("YZ", origin=(x, 0, 2.5))

    bore = axis(-4).circle(1.8).extrude(14.5)
    frame = box(5.5, 0, 2.5, 11, 12, 5).edges("|X").chamfer(.12)
    frame = frame.union(box(-.55, 0, 2.5, 1.1, 9, 5).edges("|X").fillet(.43))
    frame = frame.cut(box(3.5, 0, 5, 5.1, 4.6, 1.06))
    for i in range(9):
        frame = frame.union(box(1.32+i*.54, 0, 4.68, .23, 4.6, .42))
    for s in (-1, 1):
        frame = frame.cut(box(9.6, 5.9*s, 2.9, 1.08, .6, 4.3))
        frame = frame.cut(box(8, 3.7*s, 5, 2.9, .6, .5))
    yield "coating", frame.cut(bore).val()
    lip = axis(-3.3).circle(3).circle(1.8).extrude(1.3).edges("<X").chamfer(.12)
    yield "termination", lip.val()
    yield "coating", axis(-2).circle(3).circle(1.8).extrude(2).val()
    for x, y in ((1, -5), (1, 5), (3.5, -5), (3.5, 5), (8.5, 0)):
        post = cq.Workplane("XY", origin=(x, y, -1)).circle(.45).extrude(1.05)
        yield "coating", post.edges("<Z").chamfer(.09).val()
    for y in (-5, -2.5, 2.5, 5):
        tail = box(8.5, y, -1.49, 1, .22, 3.02).edges("|Y and <Z").fillet(.35)
        yield "pin_indicator", tail.val()
    tail = box(3.5, 0, -1.49, .22, 1, 3.02).edges("|X and <Z").fillet(.35)
    yield "termination", tail.val()
