"""SIM800L MT6261, hardware guide V1.01 figures 2–4. Pad 1 at -X,+Y."""
PART = "electronic_module_cellular_gsm_gprs_simcom_sim800l"
PACKAGE = "sim800l_lga_88"
BOUNDS = [17.8, 15.8, 2.4]
PAGE = 1
MARKING = dict(policy="illustrative_literal", text="SIM800L", physical_aspect=True,
               maximum_width_mm=8.5, maximum_height_mm=1.32, offset_x_mm=2.54, offset_y_mm=5.36)
INK = ("plastic", [.025, .028, .038], .48)
MATERIALS = {
    "coating": ("plastic", [.89, .89, .88], .59),
    "ceramic": ("plastic", [.034, .092, .062], .35),
    "termination": ("metal", [.89, .64, .27], .33),
    "shield": ("metal", [.58, .59, .61], .32),
}


def pattern():
    """SIMCom Fig. 4, pad centres in top view, +Y down."""
    for start, x in ((1, -8.1), (22, 8.1), (43, -6.45), (60, 6.45)):
        for i in range(9):
            yield start+i, x, (i-4)*1.4*(-1 if x > 0 else 1), 1.1, .9
    for start, y, count in ((10, 7.1, 12), (31, -7.1, 12), (52, 5.5, 8), (69, -5.5, 8)):
        for i in range(count):
            yield start+i, (i-(count-1)/2)*1.4*(-1 if y < 0 else 1), y, .9, 1.1
    for j, row in enumerate(((77, 86, 85, 84), (78, 87, 88, 83), (79, 80, 81, 82))):
        for i, n in enumerate(row):
            yield n, (i-1.5)*2.6, (j-1)*3., 2.3, 2.7


def solids():
    import cadquery as cq

    def panel(w, h, z, thick, r):
        return (cq.Workplane("XY", origin=(0, 0, z)).rect(w, h)
                .extrude(thick).edges("|Z").fillet(r))

    yield "ceramic", panel(17.8, 15.8, .02, .78, .13).val()
    yield "shield", panel(17.1, 15.1, .80, 1.54, .45).edges(">Z").fillet(.20).val()
    yield "coating", panel(16.35, 14.35, 2.34, .06, .33).val()
    for n, x, y, w, h in pattern():
        a, b = (w-.1)/2, (h-.1)/2
        pad = cq.Workplane("XY", origin=(x, -y, 0))
        if n == 77:
            pad = pad.polyline([(-a, -b), (a, -b), (a, b), (-a+.94, b), (-a, b-.94)]).close()
        else:
            pad = pad.rect(2*a, 2*b)
        yield "termination", pad.extrude(.02).val()
