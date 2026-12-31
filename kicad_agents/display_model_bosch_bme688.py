"""Bosch BME688 drawing p. 53 rotated into the top marking view on p. 55."""
PART = "electronic_ic_sensor_gas_humidity_pressure_temperature_lga_8_bosch_sensortec_bme688"
PACKAGE = "bosch_bme688"
BOUNDS = [3., 3., .93]
PAGE = 55
MATERIALS = {"coating": ("metal", [.62, .60, .56], .33),
             "base": ("plastic", [.042, .058, .046], .42),
             "termination": ("metal", [.7, .49, .17], .25),
             "vent": ("plastic", [.005, .005, .005], .48),
             "pin_indicator": ("plastic", [.009, .009, .009], .41)}
MARKING = dict(policy="verified_literal", text="T", offset_x_mm=.56,
               physical_aspect=True, maximum_width_mm=.36, maximum_height_mm=.55)
INK = ("plastic", [.009, .009, .009], .41)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "base", box(0, 0, .02, 3., 3., .11).edges("|Z").fillet(.034).val()
    for y in (-1.2, 1.2):
        for x in (-1.2, -.4, .4, 1.2):
            yield "termination", box(x, y, 0, .4, .4, .02).edges("|Z").fillet(.012).val()
    cap = box(0, 0, .13, 2.8, 2.8, .8).edges("|Z").fillet(.29).edges(">Z").fillet(.28)
    port = cq.Workplane("XY", origin=(-.6, .6, .43)).circle(.175).extrude(.6)
    yield "coating", cap.cut(port).val()
    yield "vent", cq.Workplane("XY", origin=(-.6, .6, .43)).circle(.174).extrude(.072).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(.937, -.937, .929)).circle(.15).extrude(.001).val()
