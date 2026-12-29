"""OSRAM LTRB GFSF p. 24, blue cathode at lower left in plan."""
PART = "electronic_led_plcc_6_rgb_independent_osram_ltrb_gfsf_abcb_qkyo"
PACKAGE = "ltrb_gfsf"
PAGE = 24
BOUNDS = [3.3, 3.4, 1.8]
MATERIALS = {"ceramic": ("plastic", [.87, .87, .82], .35),
             "coating": ("plastic", [.029, .031, .034], .42),
             "termination": ("metal", [.77, .76, .72], .29),
             "electrode": ("metal", [.54, .44, .25], .32)}


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, c)

    case = box(0, 0, .925, 3.3, 3., 1.65).edges("|Z").fillet(.07)
    window = box(0, 0, 1.53, 2.7, 2.5, 1.5).edges("|Z").fillet(.63)
    chop = (cq.Workplane("XY", origin=(0, 0, 1.25))
            .polyline([(-1.8, -1.6), (-1.25, -1.6), (-1.8, -1.05)]).close().extrude(.7))
    trim = box(0, 0, 1.775, 3.3, 3., .05).edges("|Z").fillet(.07)
    yield "coating", trim.cut(window).cut(chop).val()
    case = case.cut(window).cut(chop)
    for x in (-1.1, 0, 1.1):
        for s in (-1, 1):
            lead = (box(x, s * 1.325, .075, .5, .75, .15)
                    .union(box(x, s * 1.61, .45, .5, .18, .9))
                    .union(box(x, s * 1.5, .83, .5, .4, .14))
                    .edges("|X").fillet(.033))
            case = case.cut(lead)
            yield "termination", lead.val()
    yield "ceramic", case.val()
    for x in (-.86, 0, .86):
        yield "termination", box(x, 0, .794, .48, .54, .028).val()
        yield "electrode", box(x, 0, .857, .33, .35, .098).edges(">Z").chamfer(.026).val()
