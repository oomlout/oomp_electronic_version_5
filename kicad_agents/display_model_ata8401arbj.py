"""ATA8401ARBJ, face up with decimal points along the lower edge."""
PART = "electronic_display_led_7_segment_4_digit_red_common_cathode_ata_ata8401arbj"
PACKAGE = "ata8401arbj"
PAGE = 3
BOUNDS = [71.60, 25.70, 21.50]
MATERIALS = {"ceramic": ("plastic", [.82, .81, .76], .39),
             "face": ("plastic", [.021, .018, .020], .40),
             "lens": ("plastic", [.52, .51, .46], .31),
             "termination": ("metal", [.66, .64, .60], .29)}


def solids():
    from math import tan, radians
    import cadquery as cq

    case = cq.Workplane("XY", origin=(0, 0, .85)).rect(71.6, 25.7).extrude(7.52)
    for s in (-1, 1):
        for r in (-1, 1):
            case = case.union(cq.Workplane("XY", origin=(35.05*s, 12.10*r, .45)).box(1.5, 1.5, .90))
        for i in range(6):
            leg = cq.Workplane("XY", origin=((i-2.5)*2.54, s*11, -13)).circle(.25).extrude(13.86)
            yield "termination", leg.edges("<Z").chamfer(.04).val()
    yield "ceramic", case.edges("|Z").fillet(.09).val()
    mask = cq.Workplane("XY", origin=(0, 0, 8.37)).rect(71.6, 25.7).extrude(.12)
    yield "face", mask.edges("|Z").fillet(.095).val()

    def lens(x, y, length, vertical):
        half = length/2
        path = [(-half, 0), (.875-half, .875), (half-.875, .875), (half, 0),
                (half-.875, -.875), (.875-half, -.875)]
        if vertical:
            path = [(b, a) for a, b in path]
        outline = [(x+a+(y+b)*tan(radians(8)), y+b) for a, b in path]
        return cq.Workplane("XY", origin=(0, 0, 8.49)).polyline(outline).close().extrude(.01).val()

    for i in range(4):
        x = (i-1.5)*17.96-1.1
        for y in (-9.325, 0, 9.325):
            yield "lens", lens(x, y, 10.53, False)
        for s in (-1, 1):
            for r in (-1, 1):
                yield "lens", lens(x+s*5.5, r*4.6625, 8.86, True)
        dot = cq.Workplane("XY", origin=(x+7.35, -9.22, 8.49)).circle(1.04)
        yield "lens", dot.extrude(.01).val()
