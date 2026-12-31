"""Lucky Light W07088C/D p. 3 rotated 90° CCW. Pin 1 front left."""
PART = "electronic_display_led_matrix_8_x_8_pixel_red_row_cathode_16_pin_lucky_light_kwm_20882cvb"
PACKAGE = "kwm_20882cvb"
PAGE = 3
BOUNDS = [20., 20., 13.3]
MATERIALS = {
    "coating": ("plastic", [.75, .73, .71], .42),
    "mask": ("plastic", [.014, .013, .014], .49),
    "diffuser": ("plastic", [.85, .84, .79], .32),
    "termination": ("metal", [.72, .70, .66], .32),
}


def solids():
    import cadquery as cq

    def slab(z, h):
        return cq.Workplane("XY", origin=(0, 0, z)).box(20, 20, h, centered=(True, True, False))

    yield "coating", slab(7.4, 5.70).edges("|Z").fillet(.11).val()
    for i in range(8):
        for y in (-7.5, 7.5):
            yield "termination", cq.Workplane("XY", origin=((i-3.5)*2.5, y, 0)).circle(.225).extrude(7.4).val()
    dots = [((i-3.5)*2.5, (j-3.5)*2.5) for i in range(8) for j in range(8)]
    mask = slab(13.1, .2).edges("|Z").fillet(.11)
    yield "mask", mask.faces(">Z").workplane().pushPoints(dots).hole(1.9).val()
    for x, y in dots:
        yield "diffuser", (cq.Workplane("XY", origin=(x, y, 13.1)).circle(.949)
                           .extrude(.19).edges(">Z").fillet(.025).val())
