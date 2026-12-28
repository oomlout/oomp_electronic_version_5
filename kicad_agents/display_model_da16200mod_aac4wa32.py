"""Renesas DA16200MOD-AAC, Rev. 3.9, figures 8, 10, 11 and 14."""
PART = "electronic_module_wifi_renesas_da16200mod_aac4wa32"
PACKAGE = "da16200mod_aac4wa32"
BOUNDS = [22.1, 13.8, 3.3]
PAGE = 17
MARKING = dict(policy="verified_literal", text="M/N : DA16200MOD-AAC4WA32",
               maximum_width_mm=13.45, maximum_height_mm=.79,
               physical_aspect=True, offset_x_mm=-3.0)
INK = ("plastic", [.022, .025, .027], .40)
MATERIALS = {
    "ceramic": ("plastic", [.015, .065, .041], .45),
    "coating": ("metal", [.72, .72, .68], .47),
    "termination": ("metal", [.87, .60, .25], .29),
    "antenna": ("plastic", [.80, .76, .66], .39),
    "passive": ("plastic", [.022, .023, .030], .40),
}


def rows():
    """Top view in the pinout figure's axes, antenna uppermost."""
    for i in range(13):
        yield i + 1, -6.6, -3.25 + i
    for i in range(10):
        yield i + 14, -4.5 + i, 10.75
    for i in range(14):
        yield i + 24, 6.6, 8.75 - i - (i >= 12)


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "ceramic", block(0, 0, .018, 22.1, 13.8, .982).edges("|Z").fillet(.05).val()
    for n, x, y in rows():
        # Rotate the pinout to match the shield legend. Contacts are shorter than PCB lands.
        if 14 <= n <= 23:
            pad = block(-10.45, -x, 0, .80, .50, .018)
        else:
            pad = block(-y, -6.3 if x > 0 else 6.3, 0, .50, .80, .018)
        yield "termination", pad.val()
    yield "termination", block(-.45, -.61, 0, 4.60, 4.60, .018).val()
    outline = [(-10.525, -6.525), (10.525, -6.525), (10.525, -.975),
               (5.725, -.975), (5.725, 6.525), (-10.525, 6.525)]
    shield = cq.Workplane("XY", origin=(0, 0, 1.)).polyline(outline).close().extrude(2.30)
    yield "coating", shield.edges("|Z").fillet(.13).edges(">Z").fillet(.115).val()
    yield "antenna", block(9.64, 4.03, 1., 1.62, 3.10, 1.45).edges("|Z").fillet(.045).val()
    for y in (2.60, 5.46):
        yield "coating", block(9.64, y, 1., 1.66, .24, 1.48).edges("|Z").fillet(.035).val()
    for x, y in ((9.58, .31), (7.55, 5.27)):
        yield "passive", block(x, y, 1., .55, 1., .48).val()
        for d in (-.43, .43):
            yield "coating", block(x, y+d, 1., .57, .14, .50).val()
