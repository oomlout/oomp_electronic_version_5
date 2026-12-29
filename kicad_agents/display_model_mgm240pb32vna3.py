"""MGM240P, Silicon Labs rev 1.0 figures 8.1, 8.2 and 8.4. Display only."""
PART = "electronic_module_bluetooth_low_energy_802_15_4_silicon_labs_mgm240pb32vna3"
PACKAGE = "mgm240p"
BOUNDS = [12.9, 15., 2.15]
PAGE = 50
MARKING = dict(policy="verified_literal", text="MGM240PB32VNA3\nModel:MGM240P32A",
               maximum_width_mm=6.92, maximum_height_mm=1.49,
               offset_x_mm=-1.97, offset_y_mm=-1.27, physical_aspect=True)
MATERIALS = {"pcb": ("plastic", [.013, .014, .019], .51),
             "coating": ("metal", [.61, .58, .52], .38),
             "termination": ("metal", [.77, .51, .15], .31),
             "solder": ("metal", [.63, .64, .61], .39),
             "pin_indicator": ("plastic", [.034, .036, .038], .42)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "pcb", box(0, 0, .025, 12.9, 15., .775).val()
    for side in (-1, 1):
        for i in range(14):
            pad = box(5.25*side, 6.8-i, 0, 1.6, .6, .025)
            yield "termination", pad.edges("|Z").edges("<X" if side == 1 else ">X").fillet(.295).val()
    for i in range(8):
        yield "termination", box(i-3.5, -6.3, 0, .6, 1.6, .025).edges("|Z").edges(">Y").fillet(.295).val()
    shield = box(0, -2.8, .8, 11.8, 8.4, 1.344).edges("|Z").fillet(.19).edges(">Z").fillet(.12)
    for i in (-2.15, 2.15):
        shield = shield.cut(box(i, -7., .79, 3.32, .48, .43))
    yield "coating", shield.val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-4.84, .42, 2.144)).circle(.35).extrude(.006).val()
    # Antenna features are illustrative silhouettes, unsuitable for RF layout.
    for x in (-4.55, -3.51, -2.47, 2.47, 3.51, 4.55):
        yield "solder", box(x, 6.87, .8, .83, .31, .09).val()
    for x, y, w, d in ((0, 6.87, 3.99, .24), (-1.88, 6.25, .23, 1.05),
                       (-.91, 5.62, 2.17, .24), (.06, 4.91, .23, 1.19),
                       (1.12, 4.19, 2.33, .24), (2.17, 3.6, .23, .94)):
        yield "pcb", box(x, y, .8, w, d, .044).val()
    for x, y in ((.45, 2.17), (1.24, 2.17), (2.07, 2.17), (2.87, 2.17), (4.63, 3.21)):
        yield "solder", box(x, y, .8, .42, .24, .19).val()
    for x in (2.65, 5.15):
        yield "termination", cq.Workplane("XY", origin=(x, 4.52, .8)).circle(.51).extrude(.027).val()
