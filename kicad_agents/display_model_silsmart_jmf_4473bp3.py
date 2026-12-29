"""Silsmart JMF-4473BP3-59P6.8 p.3, display side up. Dimensions in mm."""
PART = "electronic_display_led_14_segment_4_digit_pink_common_anode_silsmart_jmf_4473bp3_59p6_8"
PACKAGE = "silsmart_jmf_4473bp3"
PAGE = 3
BOUNDS = [40., 16., 14.3]
MATERIALS = {"ceramic": ("plastic", [.85, .84, .80], .42),
             "face": ("plastic", [.028, .022, .025], .46),
             "lens": ("plastic", [.94, .51, .21], .33),
             "termination": ("metal", [.68, .67, .65], .27)}


def solids():
    from math import hypot, radians, tan
    import cadquery as cq

    case = cq.Workplane("XY", origin=(0, 0, 1.)).rect(40., 16.).extrude(6.85)
    for s in (-1, 1):
        case = case.union(cq.Workplane("XY", origin=(18.9*s, 0, .5)).box(2.2, 16., 1.))
        for i in range(8):
            x = -10.16 + i*2.54
            leg = cq.Workplane("XY", origin=(x, s*6.075, -6.3)).circle(.255).extrude(7.3)
            yield "termination", leg.edges("<Z").chamfer(.045).val()
    yield "ceramic", case.edges("|Z").fillet(.09).val()
    mask = cq.Workplane("XY", origin=(0, 0, 7.85)).rect(40., 16.).extrude(.14)
    yield "face", mask.edges("|Z").fillet(.09).val()

    def bar(x, a, b, w=.91):
        dx, dy = b[0]-a[0], b[1]-a[1]
        length = hypot(dx, dy)
        ux, uy = dx/length, dy/length
        path = []
        for t, v in ((0, 0), (.39, w/2), (length-.39, w/2),
                     (length, 0), (length-.39, -w/2), (.39, -w/2)):
            y = a[1] + t*uy + v*ux
            path.append((x + a[0] + t*ux - v*uy + y*tan(radians(10)), y))
        return cq.Workplane("XY", origin=(0, 0, 7.99)).polyline(path).close().extrude(.01).val()

    for x in (-14.4, -5.7, 4.48, 13.81):
        for s in (-1, 1):
            yield "lens", bar(x, (-3., s*5.475), (3., s*5.475), 1.)
            yield "lens", bar(x, (.14*s, 0.), (2.95*s, 0.))
            yield "lens", bar(x, (0., .78*s), (0., 4.85*s), .79)
            for r in (-1, 1):
                yield "lens", bar(x, (r*3.22, .20*s), (r*3.22, 5.19*s))
                yield "lens", bar(x, (r*.68, 1.12*s), (r*2.56, 4.62*s), .77)
    for x, y in ((.18, 1.52), (-.33, -1.29), (8.32, -5.10)):
        yield "lens", cq.Workplane("XY", origin=(x, y, 7.99)).circle(.51).extrude(.01).val()
