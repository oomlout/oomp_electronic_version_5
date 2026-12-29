"""Melexis 3901090632 Rev 12, figure 24. Rotate photo 90 degrees clockwise."""
PART = "electronic_ic_sensor_infrared_temperature_sfn_5_melexis_mlx90632sld_dcb_000_re"
PACKAGE = "mlx90632_ld"
BOUNDS = [3., 3., .95]
PAGE = 45
MARKING = dict(policy="verified_literal", text="D", rotation_degrees=270,
               physical_aspect=True, maximum_width_mm=.215, maximum_height_mm=.285,
               offset_x_mm=-.94, offset_y_mm=-.78)
INK = ("plastic", [.34, .32, .30], .49)
MATERIALS = {"coating": ("plastic", [.017, .015, .018], .4),
             "termination": ("metal", [.71, .68, .64], .34),
             "rim": ("metal", [.17, .16, .15], .41),
             "window": ("plastic", [.003, .002, .004], .105),
             "pin_indicator": INK}


def solids():
    import cadquery as cq

    def box(x, y, z, w, h, t):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, h, t, centered=(True, True, False))

    body = box(0, 0, .01, 3, 3, .94).edges("|Z").fillet(.04).edges(">Z").fillet(.026)
    for n in range(5):
        land = box(-1.30, 1.-n*.5, 0, .4, .25, .11).edges("|Z and >X").fillet(.119)
        body = body.cut(land)
        yield "termination", land.val()
    ep = box(.2, 0, 0, 2.1, 2.5, .07)
    yield "termination", ep.val()
    dot = cq.Workplane("XY", origin=(-1.18, 1.18, .94)).circle(.071).extrude(.01)
    yield "pin_indicator", dot.val()
    opening = box(.43, 0, .86, 1.43, 2.01, .09).edges("|Z").fillet(.24)
    yield "coating", body.cut(ep).cut(dot).cut(opening).val()
    window = box(.43, 0, .86, 1.32, 1.90, .075).edges("|Z").fillet(.19)
    yield "rim", opening.cut(box(.43, 0, .85, 1.32, 1.90, .12).edges("|Z").fillet(.19)).val()
    yield "window", window.val()
