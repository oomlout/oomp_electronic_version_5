"""TI DSG0008A, outline 4218900/E. Nominal WSON with a grounded slug."""
PART = "electronic_ic_power_management_efuse_wson_8_texas_instruments_tps259573dsgr"
PACKAGE = "ti_tps259573dsgr"
BOUNDS = [2., 2., .75]
PAGE = 40
MARKING = dict(policy="verified_literal", text="ES73", maximum_width_mm=1.22,
               maximum_height_mm=.37, physical_aspect=True)
INK = ("plastic", [.49, .47, .40], .46)
MATERIALS = {
    "coating": ("plastic", [.018, .020, .024], .46),
    "termination": ("metal", [.72, .69, .62], .34),
    "pin_indicator": ("plastic", [.009, .011, .012], .52),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, .025, 2., 2., .725).edges("|Z").fillet(.021).edges(">Z").fillet(.032)
    for sign in (-1, 1):
        for y in (-.75, -.25, .25, .75):
            land = box(.85*sign, y, 0, .30, .25, .105)
            body = body.cut(land)
            yield "termination", land.val()
    ep = box(0, 0, 0, .90, 1.60, .035)
    yield "termination", ep.val()
    index = cq.Workplane("XY", origin=(-.71, .71, .72)).circle(.102).extrude(.04)
    yield "coating", body.cut(ep).cut(index).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-.71, .71, .72)).circle(.101).extrude(.002).val()
