"""Melexis MLX90614ESF-BAA Fig. 41, leads untrimmed and can upright."""
PART = "electronic_sensor_temperature_infrared_90_degree_to_39_4_melexis_mlx90614esf_baa_000_tu"
PACKAGE = "mlx90614esf_baa"
BOUNDS = [9.12, 9.12, 17.1]
PAGE = 50
MATERIALS = {"coating": ("metal", [.61, .58, .54], .31),
             "termination": ("metal", [.72, .72, .70], .29),
             "insulator": ("plastic", [.06, .045, .03], .35),
             "window": ("lens", [.025, .033, .063], .13)}
MARKING = dict(policy="verified_literal", text="BAA", physical_aspect=True,
               maximum_width_mm=1.72, maximum_height_mm=.52, offset_y_mm=-3.3)
INK = ("metal", [.155, .145, .13], .45)


def solids():
    import cadquery as cq

    def disc(z, radius, depth):
        return cq.Workplane("XY", origin=(0, 0, z)).circle(radius).extrude(depth)

    flange = disc(13., 4.56, .5)
    tab = cq.Workplane("XY", origin=(0, 0, 13.25)).center(5, 0).box(1.2, 1, .50)
    flange = flange.union(tab.rotate((0, 0, 0), (0, 0, 1), 135))
    yield "coating", flange.edges("|Z").fillet(.05).val()
    can = disc(13.5, 4.1, 3.6).edges(">Z").fillet(.17)
    ring = can.cut(disc(16.99, 2.8, .2)).cut(disc(16.70, 1.75, .5))
    yield "coating", ring.val()
    yield "window", disc(16.70, 1.75, .20).val()
    for x, y in [(-2.54, 0), (0, -2.54), (2.54, 0), (0, 2.54)]:
        yield "insulator", disc(12.96, .8, .04).translate((x, y, 0)).val()
        yield "termination", disc(0, .225, 12.96).translate((x, y, 0)).val()
