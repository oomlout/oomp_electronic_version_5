"""MMC5603NJ display model. MEMSIC MMC5603NJ Rev. B, July 12 2018. Ratings p. 2, pin functions, order and marking p. 4, WLP drawing p. 17, RLP and sensitivity directions p. 18."""
PART = "electronic_ic_sensor_magnetometer_3_axis_wlp_4_memsic_mmc5603nj"
PACKAGE = "memsic_mmc5603nj"
BOUNDS = [0.82, 0.82, 0.54]
PAGE = 17
MATERIALS = {"coating": ("plastic", [.025, .022, .032], .25),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["pin_indicator"] = ("plastic", [.12, .115, .11], .40)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    yield "coating", box(0, 0, .14, .82, .82, .40, .005)
    yield "pin_indicator", disc(-.12, .12, .538, .073, .002)
    for x in (-.20, .20):
        for y in (-.20, .20):
            yield "termination", cq.Workplane("XY", origin=(x, y, .11)).sphere(.11).val()
