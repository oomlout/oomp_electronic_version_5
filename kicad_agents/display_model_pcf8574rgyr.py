"""PCF8574RGYR. TI RGY-20 outline with KiCad RGY model proportions."""
PART = "electronic_ic_interface_io_expander_8_bit_vqfn_20_texas_instruments_pcf8574rgyr"
PACKAGE = "rgy20"
BOUNDS = [3.5, 4.5, .92]
PAGE = 24
MARKING = dict(policy="verified_literal", text="PF574", physical_aspect=True,
               maximum_width_mm=2.10, maximum_height_mm=.56)
INK = ("plastic", [.44, .43, .40], .46)
MATERIALS = {
    "coating": ("plastic", [.021, .021, .023], .47),
    "termination": ("metal", [.70, .69, .67], .34),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    cap = cq.Workplane("XY", origin=(0, 0, .025)).box(3.5, 4.5, .895, centered=(True, True, False))
    yield "coating", cap.edges(">Z").fillet(.035).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-1.39, 1.89, .92)).circle(.105).extrude(.0006).val()
    pad = [(-1.025, 1.275), (-.775, 1.525), (1.025, 1.525), (1.025, -1.525), (-1.025, -1.525)]
    yield "termination", cq.Workplane("XY").polyline(pad).close().extrude(.025).val()
    for angle in range(0, 360, 90):
        end = angle % 180 == 90
        edge = 2.25 if end else 1.75
        for y in ((-.75, .75) if end else (-1.75, -1.25, -.75, -.25, .25, .75, 1.25, 1.75)):
            lead = cq.Workplane("XY", origin=(.2-edge, y, 0)).box(.4, .24, .025, centered=(True, True, False))
            lead = lead.edges("|Z and >X").fillet(.115)
            yield "termination", lead.rotate((0, 0, 0), (0, 0, 1), angle).val()
            tip = cq.Workplane("XY", origin=(-edge, y, .025)).box(.0006, .24, .175, centered=(True, True, False))
            yield "termination", tip.rotate((0, 0, 0), (0, 0, 1), angle).val()
