"""NXP SOT909-1 display only. Fig. 40, p. 57, PCF8523 Rev. 7."""
PART = "electronic_ic_clock_management_real_time_clock_calendar_hvson_8_ep_4x4_nxp_pcf8523tk_1_118"
PACKAGE = "hvson8_sot909_1"
BOUNDS = [4., 4., .85]
PAGE = 2
MATERIALS = {
    "coating": ("plastic", [.028, .030, .034], .54),
    "termination": ("metal", [.68, .67, .63], .32),
    "pin_indicator": ("plastic", [.27, .26, .24], .53),
}
MARKING = dict(policy="verified_literal", text="8523", maximum_width_mm=2.1,
               maximum_height_mm=.7, physical_aspect=True)


def solids():
    import cadquery as cq

    def block(x, y, z, width, depth, height):
        return cq.Workplane("XY").box(width, depth, height).translate((x, y, z + height / 2))

    # Pin 1 top left. Standoff, exposed lead height and index form illustrative.
    body = block(0, 0, .035, 4, 4, .815).edges("|Z").fillet(.06).faces(">Z").edges().chamfer(.03)
    for sign in (-1, 1):
        for y in (1.2, .4, -.4, -1.2):
            terminal = block(sign * 1.74, y, 0, .52, .35, .18).edges("|Z").fillet(.035)
            body = body.cut(terminal)
            yield "termination", terminal.val()
    pad = block(0, 0, 0, 2.2, 3.1, .18).edges("|Z").fillet(.035)
    body = body.cut(pad)
    yield "termination", pad.val()
    dot = cq.Workplane("XY", origin=(-1.48, 1.42, .844)).circle(.135).extrude(.006)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
