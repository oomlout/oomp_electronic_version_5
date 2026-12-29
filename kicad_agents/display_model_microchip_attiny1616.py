"""ATtiny1616-MNR, C04-21496A VQFN. Dimensions in mm, +Y towards pin 1."""
PART = "electronic_ic_microcontroller_8_bit_avr_16_kb_flash_vqfn_20_microchip_attiny1616_mnr"
PACKAGE = "microchip_u2b"
BOUNDS = [3., 3., .85]
PAGE = 1
MARKING = dict(policy="verified_literal", text="T1616", physical_aspect=True,
               maximum_width_mm=1.48, maximum_height_mm=.36, offset_y_mm=.66)
MATERIALS = {
    "coating": ("plastic", [.032, .031, .034], .46),
    "termination": ("metal", [.70, .69, .67], .33),
    "pin_indicator": ("plastic", [.35, .34, .32], .49),
}


def solids():
    import cadquery as cq

    def block(x, y, z, length, width, height):
        return cq.Workplane("XY", origin=(x, y, z)).box(length, width, height, centered=(True, True, False))

    cap = block(0, 0, .035, 3, 3, .815).edges(">Z").fillet(.03)
    yield "pin_indicator", cq.Workplane("XY", origin=(-1.12, 1.12, .85)).circle(.10).extrude(.0005).val()
    yield "termination", block(0, 0, 0, 1.7, 1.7, .035).val()
    # Use a 0.04 step with 0.125 recess height at the package edge.
    for angle in range(0, 360, 90):
        for row in range(-2, 3):
            y = row * .4
            lead = block(-1.3, y, 0, .4, .2, .203)
            step = block(-1.48, y, 0, .04, .2, .125)
            turn = lambda body: body.rotate((0, 0, 0), (0, 0, 1), angle)
            cap = cap.cut(turn(lead))
            yield "termination", turn(lead.cut(step)).val()
    yield "coating", cap.val()
