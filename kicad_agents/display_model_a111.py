"""Acconeer A111 v2.9, nominal fcCSP and schematic antenna silhouettes."""
PART = "electronic_ic_sensor_radar_60_ghz_fccsp_50_acconeer_a111_001_t_r"
PACKAGE = "a111_fccsp50"
BOUNDS = [5.2, 5.5, .88]
PAGE = 5
MARKING = dict(policy="illustrative_literal", text="acconeer", physical_aspect=True,
               maximum_width_mm=2.1, maximum_height_mm=.39, rotation_degrees=270,
               offset_y_mm=1.26)
INK = ("metal", [.56, .51, .43], .47)
MATERIALS = {
    "coating": ("plastic", [.017, .035, .032], .36),
    "antenna": ("metal", [.046, .058, .048], .39),
    "termination": ("metal", [.67, .68, .68], .28),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    board = cq.Workplane("XY", origin=(0, 0, .23)).box(5.2, 5.5, .648, centered=(True, True, False))
    yield "coating", board.edges().fillet(.035).val()
    face = cq.Workplane("XY", origin=(0, 0, .878))
    triangle = [(-2.41, 2.56), (-2.07, 2.56), (-2.41, 2.22)]
    yield "pin_indicator", face.polyline(triangle).close().extrude(.002).val()
    for side in (-1, 1):
        outline = [(1, -.11), (1.39, -.11), (1.39, -.72), (1.86, -.72),
                   (1.86, .72), (1.39, .72), (1.39, .11), (1, .11)]
        strip = face.polyline([(side*x, y) for x, y in outline]).close()
        yield "antenna", strip.extrude(.002).val()
    for j, columns in enumerate(("23456789", "1290", "1290", "1290", "1290",
                                 "1290", "10", "1290", "12356890", "23456789")):
        for digit in columns:
            x = ((int(digit) or 10) - 5.5) * .5
            ball = cq.Workplane("XY", origin=(x, (4.5-j)*.5, .15)).sphere(.15)
            yield "termination", ball.cut(board).val()
