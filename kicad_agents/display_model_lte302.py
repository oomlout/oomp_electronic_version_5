"""Lite-On LTE-302 p. 1. Side lens looks down -Y, shorter cathode at left."""
PART = "electronic_led_side_looking_infrared_940nm_water_clear_lite_on_lte_302"
PACKAGE = "lite_on_lte_302"
PAGE = 1
BOUNDS = [4.4, 2.25, 19.42]
MATERIALS = {
    "termination": ("metal", [.76, .73, .69], .26),
    "lens": ("lens", [.94, .96, .98], .13),
    "die": ("metal", [.78, .45, .12], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    base, axis = 13.7, 18.20
    body = box(0, 0, base+2.86, 4.4, 1.50, 5.72).edges().fillet(.057)
    lens = cq.Solid.makeSphere(.75, (0, -.75, axis), (0, -1, 0), 0, 90)
    yield "lens", body.val().fuse(lens)
    for x, z in ((-1.27, 1.), (1.27, 0.)):
        lead = box(x, 0, (axis+z)/2, .50, .50, axis-z)
        yield "termination", lead.edges("|Z").fillet(.018).val()
    yield "termination", box(-.54, 0, axis-.15, 1.5, .42, .30).val()
    yield "termination", cq.Solid.makeCone(.28, .51, .32, (0, 0, axis), (0, -1, 0))
    yield "die", box(0, -.36, axis, .27, .08, .27).val()
