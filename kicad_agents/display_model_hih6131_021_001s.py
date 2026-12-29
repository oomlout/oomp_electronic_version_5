"""Honeywell HIH6131, Fig. 4. Filter details estimated from the product photo."""
PART = "electronic_ic_sensor_humidity_temperature_soic_8_honeywell_hih6131_021_001s"
PACKAGE = "hih6131_filtered_soic_8"
BOUNDS = [4.9, 6., 2.055]
PAGE = 11
MATERIALS = {
    "coating": ("plastic", [.040, .036, .039], .49),
    "lid": ("plastic", [.017, .016, .019], .39),
    "termination": ("metal", [.72, .70, .68], .31),
    "sensor": ("plastic", [.55, .38, .19], .56),
    "mesh": ("plastic", [.52, .49, .44], .42),
}


def solids():
    import math
    import cadquery as cq
    base = cq.Workplane("XY", origin=(0, 0, .15)).rect(4.9, 3.9).extrude(.54)
    yield "coating", base.edges("|Z").fillet(.22).edges("<Z").fillet(.06).val()
    lid = cq.Workplane("XY", origin=(0, 0, .69)).rect(4.90, 3.90).extrude(1.365, taper=5)
    lid = lid.edges(">Z").fillet(.11)
    x0, r = -.51, 1.43
    port = cq.Workplane("XY", origin=(x0, 0, 1.71)).circle(r).extrude(.5)
    yield "lid", lid.cut(port).val()
    sensor = cq.Workplane("XY", origin=(x0, 0, 1.71)).circle(.92).extrude(.08)
    yield "sensor", sensor.val()
    # Two fine crossed layers. Limit each strip to the aperture.
    for angle, z in ((45, 1.94), (-45, 1.96)):
        for i in range(-12, 13):
            y = .11 * i
            length = 2 * math.sqrt(r**2 - (abs(y) + .017)**2)
            strip = cq.Workplane("XY", origin=(0, y, z)).rect(length, .034).extrude(.02)
            yield "mesh", strip.rotate((0, 0, 0), (0, 0, 1), angle).translate((x0, 0, 0)).val()
    profile = [(1.95, .487), (2.19, .487), (2.37, .07), (2.46, 0), (3., 0),
               (3., .203), (2.535, .203), (2.35, .63), (2.27, .69), (1.95, .69)]
    for angle in (0, 180):
        for x in (-1.905, -.635, .635, 1.905):
            lead = cq.Workplane("YZ", origin=(x-.205, 0, 0)).polyline(profile).close().extrude(.41)
            yield "termination", lead.edges("|X").fillet(.035).rotate((0, 0, 0), (0, 0, 1), angle).val()
