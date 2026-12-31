"""LAPIS FEDL8511-05 p. 6. Exposed optical face as drawn, top view."""
PART = "electronic_ic_sensor_ultraviolet_c_tqfn_12_rohm_ml8511_00fcz05b"
PACKAGE = "rohm_ml8511"
BOUNDS = [4., 3.7, .73]
PAGE = 6
MATERIALS = {
    "coating": ("plastic", [.82, .8, .75], .43),
    "termination": ("metal", [.95, .68, .2], .34),
    "resin": ("plastic", [.08, .09, .13], .14),
    "index": ("plastic", [.15, .14, .135], .52),
}


def solids():
    import cadquery as cq
    scr = cq.Workplane("XY").box(3.4, 2.84, .1).edges("|Z").fillet(.20)
    scr = scr.translate((0, 0, .68))
    base = cq.Workplane("XY").box(4., 3.7, .70).edges("|Z").fillet(.15)
    yield "resin", scr.val()
    # Unplated alignment stripe at the lower-left viewed from above.
    stripe = cq.Workplane("XY").box(.095, .45, .005).translate((-1.845, -1.17, .7275))
    yield "index", stripe.val()
    yield "coating", base.translate((0, 0, .38)).cut(scr).cut(stripe).val()
    for x in (-1.5, -.5, .5, 1.5):
        for y in (-1.5, -.5, .5, 1.5):
            if max(abs(x), abs(y)) == 1.5:
                yield "termination", cq.Workplane("XY").box(.40, .40, .03).translate((x, y, .015)).val()
