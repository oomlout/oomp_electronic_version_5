"""10142048-20 display model. TE HTU31D Rev 4, May 2022, digital section. PDF pp. 3–6 ratings, 7 pin map, 8 address, 15 package, 16 marking and thermal rules, 17 copper, 18 handling, 19 orders."""
PART = "electronic_ic_sensor_humidity_temperature_dfn_6_ep_te_connectivity_10142048_20"
PACKAGE = "te_htu31d"
BOUNDS = [2.5, 2.5, 0.9]
PAGE = 16
MATERIALS = {"coating": ("plastic", [.022, .021, .021], .38),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["sensing_area"] = ("metal", [.16, .12, .08], .42)
MARKING = dict(policy="verified_literal", text='HTU31', rotation_degrees=0,
               physical_aspect=True, maximum_width_mm=1.63, maximum_height_mm=0.337,
               offset_x_mm=0, offset_y_mm=-0.47)
INK = ("plastic", [.60, .57, .50], .45)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    shell = box(0, 0, .02, 2.50, 2.50, .88, .04)
    port_y = 1.25 - .197 - .33
    opening = (cq.Workplane("XY", origin=(0, port_y, .60))
               .box(.86, .66, .80).edges("|Z").fillet(.14).val())
    yield "coating", shell.cut(opening)
    yield "sensing_area", box(0, port_y, .195, .63, .43, .043, .018)
    ep = [(-.6, -1.05), (.26, -1.05), (.60, -.71), (.60, 1.05), (-.60, 1.05)]
    yield "termination", cq.Workplane("XY").polyline(ep).close().extrude(.04).val()
    for x in (-1.10, 1.10):
        for y in (-.80, 0., .80):
            yield "termination", box(x, y, 0, .30, .40, .203, .010)
