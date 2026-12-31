"""TMP119AIYBGR display model. TI SNIS236 January 2024. Features p. 1, pins p. 5, limits p. 6, YBG outline and lands pp. 42–44, order and marking p. 45."""
PART = "electronic_ic_sensor_temperature_digital_dsbga_6_texas_instruments_tmp119aiybgr"
PACKAGE = "ti_tmp119_ybg"
BOUNDS = [0.95, 1.488, 0.48]
PAGE = 45
MATERIALS = {"coating": ("plastic", [.024, .021, .032], .22),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["pin_indicator"] = ("plastic", [.12, .115, .11], .40)
MARKING = dict(policy="verified_literal", text='OQ', rotation_degrees=0,
               physical_aspect=True, maximum_width_mm=0.56, maximum_height_mm=0.235,
               offset_x_mm=0, offset_y_mm=0)
INK = ("plastic", [.60, .57, .50], .45)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    yield "coating", box(0, 0, .19, .95, 1.488, .29, .006)
    yield "pin_indicator", disc(-.34, .61, .479, .046, .001)
    # Ball tips touch the board plane. Embed the upper caps in the die.
    for x in (-.20, .20):
        for y in (-.40, 0, .40):
            yield "termination", cq.Workplane("XY", origin=(x, y, .125)).sphere(.125).val()
