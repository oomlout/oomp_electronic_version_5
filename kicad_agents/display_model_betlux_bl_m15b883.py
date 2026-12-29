"""BetLux BL-M15X883 p. 3 and Adafruit assembly photo 2803, pin 1 front left."""
PART = "electronic_display_led_matrix_8_x_8_pixel_red_row_anode_16_pin_betlux_bl_m15b883uhr_11"
PACKAGE = "betlux_bl_m15b883"
BOUNDS = [37.6, 37.6, 14.8]
PAGE = 3
MATERIALS = {
    "coating": ("plastic", [.78, .76, .71], .43),
    "mask": ("plastic", [.013, .012, .013], .49),
    "diffuser": ("plastic", [.88, .87, .82], .32),
    "termination": ("metal", [.72, .70, .66], .32),
    "legend": ("plastic", [.074, .065, .061], .48),
}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "coating", block(0, .003, 9.4, 37.6, 37.594, 5.14).edges("|Z").fillet(.13).val()
    for sx in (-1, 1):
        for sy in (-1, 1):
            foot = (cq.Workplane("XY", origin=(sx*17.68, sy*17.68, 4.5))
                    .rect(1.94, 1.94).workplane(offset=4.9).center(-sx*.83, -sy*.83)
                    .rect(3.6, 3.6).loft())
            yield "coating", foot.val()
    for i in range(8):
        for y in (-14.1, 14.1):
            yield "termination", cq.Workplane("XY", origin=((i-3.5)*2.54, y, 0)).circle(.255).extrude(9.4).val()

    dots = [((i-3.5)*4.7, (j-3.5)*4.7) for i in range(8) for j in range(8)]
    front = block(0, 0, 14.54, 37.6, 37.6, .26).edges("|Z").fillet(.13)
    yield "mask", front.faces(">Z").workplane().pushPoints(dots).hole(3.7).val()
    for x, y in dots:
        yield "diffuser", (cq.Workplane("XY", origin=(x, y, 14.54)).circle(1.848)
                           .extrude(.25).edges(">Z").fillet(.045).val())
    face = cq.Workplane("XZ", origin=(-16.4, -18.794, 11.67))
    line = face.text("BL-M15B883UHR-11", 1.57, .006, font="Arial", halign="left", combine=False)
    for char in line.val().Solids():
        yield "legend", char
