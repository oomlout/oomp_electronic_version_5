"""COM-11620. Case per C-31 p. 1, provisional terminal layout from Digital Sandbox U3."""
PART = "electronic_potentiometer_slide_20_mm_10000_ohm_sparkfun_com_11620"
PACKAGE = "sparkfun_com_11620"
PAGE = 1
BOUNDS = [35., 9.5, 20.]
MATERIALS = {"coating": ("metal", [.58, .6, .62], .28),
             "termination": ("metal", [.76, .71, .65], .32),
             "track": ("plastic", [.32, .118, .039], .48),
             "lever": ("plastic", [.013, .012, .014], .34),
             "guide": ("plastic", [.79, .77, .71], .46)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    frame = box(0, 0, 2.1, 35, 9.5, 4.4).edges(">Z").fillet(.28)
    frame = frame.cut(box(0, 0, 1.9, 34.25, 8.78, 4.27))
    frame = frame.cut(box(0, 0, 6, 26.7, 3.06, 1))
    for x in (-15.5, 15.5):
        boss = cq.Workplane("XY", origin=(x, 0, 4.6)).circle(1.49).extrude(1.6)
        frame = frame.union(boss).cut(cq.Workplane("XY", origin=(x, 0, 4.5)).circle(.90).extrude(2.2))
    yield "coating", frame.val()
    yield "track", box(0, 0, .81, 34.88, 9.36, 1.29).val()
    yield "lever", box(0, 0, 2.1, 30.5, 6, .46).val()
    for side in (-1, 1):
        for x in (-9., -3.5, 3.5, 9.):
            yield "coating", box(x, side*4.52, 0, 1.81, .46, 2.11).edges("<Z").fillet(.15).val()
        yield "termination", box(0, side*1.31, 2.56, 29., .43, .05).val()
    yield "guide", box(-4, 0, 5.57, 9., 4.73, .5).val()
    lever = box(-4, 0, 6.07, 5., 1.8, 5.43).union(box(-4, 0, 11.5, 4., 1.8, 5.))
    for side in (-1, 1):
        lever = lever.cut(box(-4, side*.88, 6.1, 2., .56, 9.35))
    yield "lever", lever.edges(">Z").fillet(.11).val()
    for x, y in ((-16.75, -2.), (-16.75, 2.), (16.75, -2.)):
        yield "termination", box(x, y, -3.5, .36, .75, 4.31).edges("<Z").chamfer(.1).val()
