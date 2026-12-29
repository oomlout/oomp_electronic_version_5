"""YSD-439AR6B-35, Young Sun p.2. Face up, pin 1 at lower left."""
PART = "electronic_display_led_7_segment_4_digit_red_common_anode_young_sun_ysd_439ar6b_35"
PACKAGE = "ysd_439ar6b_35"
PAGE = 2
BOUNDS = [40.18, 12.80, 10.9]
MATERIALS = {"ceramic": ("plastic", [.82, .81, .76], .39),
             "face": ("plastic", [.021, .018, .020], .40),
             "lens": ("plastic", [.52, .51, .46], .31),
             "termination": ("metal", [.66, .64, .60], .29)}


def solids():
    from math import tan, radians
    import cadquery as cq

    case = cq.Workplane("XY", origin=(0, 0, .85)).rect(40.18, 12.8).extrude(6.02)
    for s in (-1, 1):
        for r in (-1, 1):
            case = case.union(cq.Workplane("XY", origin=(19.34*s, 5.65*r, .45)).box(1.5, 1.5, .90))
        for i in range(8):
            leg = cq.Workplane("XY", origin=((i-3.5)*2.54, s*5.08, -3.9)).circle(.25).extrude(4.77)
            yield "termination", leg.edges("<Z").chamfer(.04).val()
    yield "ceramic", case.edges("|Z").fillet(.09).val()
    mask = cq.Workplane("XY", origin=(0, 0, 6.87)).rect(40.18, 12.8).extrude(.12)
    yield "face", mask.edges("|Z").fillet(.095).val()

    def lens(x, y, length, vertical):
        half = length/2
        path = [(-half, 0), (.44-half, .44), (half-.44, .44), (half, 0),
                (half-.44, -.44), (.44-half, -.44)]
        if vertical:
            path = [(b, a) for a, b in path]
        outline = [(x+a+(y+b)*tan(radians(10)), y+b) for a, b in path]
        return cq.Workplane("XY", origin=(0, 0, 6.99)).polyline(outline).close().extrude(.01).val()

    for x in (-15.86, -5.70, 4.46, 14.62):
        for y in (-4.56, 0, 4.56):
            yield "lens", lens(x, y, 4.90, False)
        for s in (-1, 1):
            for r in (-1, 1):
                yield "lens", lens(x+s*2.55, r*2.28, 4.24, True)
    for x, y in [(-12., -4.52), (-1.84, -4.52), (8.32, -4.52), (18.48, -4.52),
                 (.23, 2.18), (-.53, -2.18), (10.70, 4.52)]:
        yield "lens", cq.Workplane("XY", origin=(x, y, 6.99)).circle(.58).extrude(.01).val()