"""TI SWRS126 figures 2, 7 and 8. Display in the orientation of the printed legend."""
PART = "electronic_module_wifi_texas_instruments_cc3000mod"
PACKAGE = "cc3000mod"
BOUNDS = [16.3, 13.5, 2]
PAGE = 11
MARKING = dict(policy="verified_literal", text="CC3000MOD", physical_aspect=True,
               maximum_width_mm=8.3, maximum_height_mm=1.08,
               text_regions_mm=[["CC3000MOD", 0, 1.38, 8.30, 1.08]])
INK = ("plastic", [.099, .081, .065], .55)
MATERIALS = {
    "coating": ("metal", [.69, .64, .55], .37),
    "ceramic": ("plastic", [.018, .073, .036], .38),
    "termination": ("metal", [.92, .61, .18], .29),
    "pin_indicator": INK,
}


def lands():
    """Figure 2, KiCad axes with Y down."""
    for sign in (1, -1):
        for i in range(10):
            yield (1 if sign == 1 else 19)+i, -5.85*sign, round((i-4.5)*1.2*sign, 2), 1.2, .7
        for i in range(8):
            yield (11 if sign == 1 else 29)+i, round((i-3.5)*1.2*sign, 2), 7.25*sign, .7, 1.2
        for i in range(3):
            yield (37 if sign == 1 else 40)+i, -2.15*sign, (i-1)*3.6, 2.4, 1.9
        yield 43 if sign == 1 else 45, -5.85*sign, -7.25*sign, 1.2, 1.2
        yield 44 if sign == 1 else 46, -5.85*sign, 7.25*sign, 1.2, 1.2


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for _, x, y, w, h in lands():
        yield "termination", box(y, x, 0, h, w, .04).edges("|Z").fillet(.06).val()
    yield "ceramic", box(0, 0, .04, 16.3, 13.5, .63).edges("|Z").fillet(.06).val()
    rim = box(0, 0, .67, 15.93, 13.05, 1.33).edges("|Z").fillet(.32).edges(">Z").fillet(.19)
    index = cq.Workplane("XY", origin=(-4.6, -3.15, 1.991)).circle(.48).extrude(.009)
    yield "coating", rim.cut(index).val()
    yield "pin_indicator", index.val()
