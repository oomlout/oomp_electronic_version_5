"""HDC3021DEHR display model. TI SNAS778D revised July 2024. Pin functions p. 4, layout pp. 35–37, DEH0008A-C01 pp. 44–46, unprotected family cavity p. 41, order and mark p. 50."""
PART = "electronic_ic_sensor_humidity_temperature_wson_8_ep_texas_instruments_hdc3021dehr"
PACKAGE = "ti_hdc3021_deh"
BOUNDS = [2.5, 2.5, 0.75]
PAGE = 50
MATERIALS = {"coating": ("plastic", [.022, .021, .021], .38),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["pin_indicator"] = ("plastic", [.12, .115, .11], .40)
MATERIALS["sensing_area"] = ("metal", [.16, .11, .075], .39)
MARKING = dict(policy="verified_literal", text='P H', rotation_degrees=0,
               physical_aspect=True, maximum_width_mm=1.01, maximum_height_mm=0.31,
               offset_x_mm=0, offset_y_mm=-0.855)
INK = ("plastic", [.60, .57, .50], .45)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    mould = box(0, 0, .025, 2.5, 2.5, .725, .052)
    yield "coating", mould.cut(disc(0, 0, .44, .456, .40))
    yield "sensing_area", disc(0, 0, .439, .306, .012)
    yield "pin_indicator", disc(-.95, .95, .748, .118, .002)
    yield "termination", box(0, 0, 0, 1.20, 1.9, .10, .016)
    for sign in (-1, 1):
        for y in (-.75, -.25, .25, .75):
            yield "termination", box(sign*1.05, y, 0, .40, .25, .106, .019)
