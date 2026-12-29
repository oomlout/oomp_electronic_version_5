"""Lumileds DS208 Fig. 2 and AB208 Fig. 1. Cathode at positive X."""
PART = "electronic_led_3014_white_5700_kelvin_lumileds_l130_5780001400001"
PACKAGE = "luxeon_3014"
PAGE = 7
BOUNDS = [3.1, 1.4, .75]
MATERIALS = {"ceramic": ("plastic", [.88, .85, .80], .41),
             "coating": ("lens", [.98, .51, .073], .39),
             "termination": ("metal", [.79, .69, .56], .29)}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    body = block(0, 0, .375, 2.8, 1.4, .71).edges("|Z").fillet(.022)
    notch = (cq.Workplane("XY", origin=(0, 0, .5))
             .polyline([(1., -.75), (1.5, -.25), (1.5, -.75)]).close().extrude(.3))
    body = body.cut(notch)
    for y in (-.7, .7):
        body = body.cut(block(0, y, .14, 1., .19, .32).edges("|Z").fillet(.05))
    lens = block(0, 0, .7, 2.48, 1.15, .10).edges("|Z").fillet(.33)
    yield "coating", lens.edges(">Z").fillet(.016).val()
    body = body.cut(lens)
    for x, w, d in ((-1.125, .85, .70), (.725, 1.65, .80)):
        lead = block(x, 0, .15, w, d, .3).edges("|Z").fillet(.018)
        for y in (-.15, .15):
            lead = lead.cut(block(1.55 if x > 0 else -1.55, y, .15, .07, .06, .4))
        body = body.cut(lead)
        yield "termination", lead.val()
    yield "ceramic", body.val()
