"""Microchip C04-21380A, top index at -X,+Y."""
PART = "electronic_ic_microcontroller_8_bit_avr_8_kb_flash_vqfn_20_microchip_attiny816_mnr"
PACKAGE = "microchip_reb"
BOUNDS = [3., 3., .85]
PAGE = 569
MARKING = dict(policy="verified_literal", text="AT816", physical_aspect=True,
               maximum_width_mm=1.56, maximum_height_mm=.38, offset_y_mm=.83, offset_x_mm=.06)
MATERIALS = {
    "coating": ("plastic", [.025, .025, .031], .46),
    "termination": ("metal", [.70, .69, .67], .33),
    "pin_indicator": ("plastic", [.35, .34, .32], .49),
}


def solids():
    import cadquery as cq
    cap = (cq.Workplane("XY", origin=(0, 0, .035))
           .box(3, 3, .815, centered=(True, True, False)).edges(">Z").fillet(.03))
    dot = cq.Workplane("XY", origin=(-.98, .86, .84)).circle(.105).extrude(.01)
    yield "pin_indicator", dot.val()
    cap = cap.cut(dot)
    yield "termination", (cq.Workplane("XY").polyline([
        (-.85, .50), (-.50, .85), (.85, .85), (.85, -.85), (-.85, -.85)])
        .close().extrude(.035).val())
    for angle in (0, 90, 180, 270):
        for row in range(-2, 3):
            lead = cq.Workplane("XY", origin=(-1.3, row*.4, 0)).box(
                .4, .2, .203, centered=(True, True, False))
            if abs(row) == 2:
                lead = lead.edges("|Z and >X and " + (">Y" if row > 0 else "<Y")).chamfer(.09)
            lead = lead.rotate((0, 0, 0), (0, 0, 1), angle)
            cap = cap.cut(lead)
            yield "termination", lead.val()
    yield "coating", cap.val()
