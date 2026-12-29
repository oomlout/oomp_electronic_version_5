"""Young Sun YSD-160AR4B-8, front p. 2 and COM-08546 end stamp."""
PART = "electronic_display_led_7_segment_1_digit_red_common_anode_young_sun_ysd_160ar4b_8"
PACKAGE = "ysd_160ar4b_8"
PAGE = 2
BOUNDS = [18., 25., 12.30]
MATERIALS = {"ceramic": ("plastic", [.85, .83, .76], .39),
             "face": ("plastic", [.017, .014, .016], .38),
             "lens": ("plastic", [.61, .57, .51], .33),
             "termination": ("metal", [.66, .64, .60], .29)}


def solids():
    from math import tan, radians
    import cadquery as cq

    case = cq.Workplane("XY", origin=(0, 0, .8)).rect(18, 24.96).extrude(7.36)
    for s in (-1, 1):
        for r in (-1, 1):
            case = case.union(cq.Workplane("XY", origin=(8.44*s, 11.90*r, .42)).box(1.12, 1.16, .84))
        for i in range(-2, 3):
            leg = cq.Workplane("XY", origin=(i*2.54, s*10, -4)).circle(.25).extrude(4.8)
            yield "termination", leg.edges("<Z").chamfer(.04).val()
    yield "ceramic", case.edges("|Z").fillet(.08).val()
    end = cq.Workplane("XZ", origin=(-1.1, -12.48, 4.44))
    for glyph in end.text("YS", 5.2, .014, font="Arial", combine=False).val().Solids():
        yield "face", glyph
    mask = cq.Workplane("XY", origin=(0, 0, 8.16)).rect(18., 25.).extrude(.13)
    yield "face", mask.edges("|Z").fillet(.11).val()

    def lens(x, y, length, upright):
        h = length / 2
        path = [(-h, 0), (.6-h, .6), (h-.6, .6), (h, 0), (h-.6, -.6), (.6-h, -.6)]
        if upright:
            path = [(b, a) for a, b in path]
        outline = [(x+a+(y+b)*tan(radians(10)), y+b) for a, b in path]
        return cq.Workplane("XY", origin=(0, 0, 8.29)).polyline(outline).close().extrude(.01).val()

    for y in (-6.9, 0, 6.9):
        yield "lens", lens(0., y, 7.36, False)
    for s in (-1, 1):
        for r in (-1, 1):
            yield "lens", lens(s*3.9, r*3.45, 6.36, True)
        yield "lens", cq.Workplane("XY", origin=(s*7.46, -6.70, 8.29)).circle(.73).extrude(.01).val()
