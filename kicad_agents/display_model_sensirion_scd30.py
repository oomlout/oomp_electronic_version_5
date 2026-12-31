"""SCD30 display model. Sensirion SCD30 Version 1.0 D1 May 2020. Photo and specifications pp. 1–3, outline p. 4, pinout and order p. 5."""
PART = "electronic_module_sensor_gas_carbon_dioxide_sensirion_scd30"
PACKAGE = "sensirion_scd30"
BOUNDS = [35, 23, 7]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.022, .021, .021], .38),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["board"] = ("plastic", [.087, .143, .033], .46)
MATERIALS["optics"] = ("plastic", [.042, .038, .034], .23)
MATERIALS["shield"] = ("metal", [.55, .55, .49], .28)
MATERIALS["termination"] = ("metal", [.83, .57, .18], .32)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    # Fig. 2, VDD at upper left. Model the sensor, not its joining header.
    pcb = box(0, 0, .27, 35., 23., 1.60, .047)
    for i in range(7):
        x = -16.1 + 2.54*i
        drill = disc(x, 10.1, .18, .50, 1.82)
        pcb = pcb.cut(drill)
        yield "termination", disc(x, 10.1, .25, .90, 1.64).cut(drill)
    yield "board", pcb
    yield "coating", box(-.3, -3.04, 1.84, 33.1, 14.64, .99, .34)
    yield "coating", box(-.3, -3.04, 0., 30., 10., .31, .09)
    for side in (-1, 1):
        yield "coating", box(-.3, -3.04+side*6.35, 2.6, 28.35, 2.04, 3.88, .51)
        yield "coating", box(-.3+side*13.6, -3.04, 2.5, 5.90, 11.5, 4.50, .42)
        yield "shield", box(-.3, -3.04+side*6.47, 6.39, 3.84, .81, .19, .072)
    for x, length, radius in [(-6., 10., 2.11), (4.65, 11.29, 2.70)]:
        path = cq.Workplane("YZ", origin=(x-length/2, -3.04, 3.99)).circle(radius)
        yield "optics", path.extrude(length).edges().fillet(.22).val()
    for x in (-15.41, 14.81):
        for y in (-7.46, 1.38):
            yield "shield", disc(x, y, 6.98, .61, .02)
    for i in range(8):
        x = -14.2+3.1*i
        yield "coating", box(x, 6.71, 1.87, 1.4, .76, .58, .07)
        for side in (-1, 1):
            yield "termination", box(x+side*.65, 6.71, 1.87, .27, .80, .62, .055)
