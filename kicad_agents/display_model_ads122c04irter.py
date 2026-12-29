"""ADS122C04IRTER. TI RTE0016D drawing 4219118/A, sectioned leads illustrative."""
PART = "electronic_ic_converter_analog_to_digital_24_bit_wqfn_16_texas_instruments_ads122c04irter"
PACKAGE = "rte0016d"
BOUNDS = [3., 3., .75]
PAGE = 1
MARKING = dict(policy="verified_literal", text="122C", physical_aspect=True,
               maximum_width_mm=1.72, maximum_height_mm=.46, offset_y_mm=.22)
INK = ("plastic", [.44, .43, .40], .46)
MATERIALS = {
    "coating": ("plastic", [.021, .021, .023], .47),
    "termination": ("metal", [.70, .69, .67], .34),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    cap = cq.Workplane("XY", origin=(0, 0, .025)).box(3, 3, .725, centered=(True, True, False))
    yield "coating", cap.edges(">Z").fillet(.035).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-1.2, 1.2, .75)).circle(.105).extrude(.0006).val()
    pad = [(-.4, .28), (-.28, .4), (.4, .4), (.4, -.4), (-.4, -.4)]
    yield "termination", cq.Workplane("XY").polyline(pad).close().extrude(.025).val()
    for angle in range(0, 360, 90):
        for y in (-.75, -.25, .25, .75):
            lead = cq.Workplane("XY", origin=(-1.30, y, 0)).box(.4, .24, .025, centered=(True, True, False))
            lead = lead.edges("|Z and >X").fillet(.115)
            yield "termination", lead.rotate((0, 0, 0), (0, 0, 1), angle).val()
            tip = cq.Workplane("XY", origin=(-1.5, y, .025)).box(.0006, .24, .175, centered=(True, True, False))
            yield "termination", tip.rotate((0, 0, 0), (0, 0, 1), angle).val()
