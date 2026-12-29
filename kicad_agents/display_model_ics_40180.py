"""InvenSense DS-000021 Figs. 11, 13 and 14. Pin one lower left, bottom port right."""
PART = "electronic_sensor_microphone_analog_bottom_port_lga_5_invensense_ics_40180"
PACKAGE = "ics_40180"
PAGE = 12
BOUNDS = [3.50, 2.65, .98]
MARKING = dict(policy="verified_literal", text="180", physical_aspect=True,
               rotation_degrees=180, maximum_width_mm=1.24, maximum_height_mm=.47,
               offset_x_mm=.48, offset_y_mm=.03)
INK = ("plastic", [.11, .10, .10], .50)
MATERIALS = {
    "ceramic": ("plastic", [.175, .085, .053], .45),
    "coating": ("metal", [.78, .77, .74], .40),
    "termination": ("metal", [.89, .65, .22], .24),
    "index": INK,
}


def solids():
    import cadquery as cq

    def plane(z, x=0, y=0):
        return cq.Workplane("XY", origin=(x, y, z))

    base = plane(.01).rect(3.50, 2.65).extrude(.22)
    bore = plane(0, .71).circle(.125).extrude(.24)
    yield "ceramic", base.cut(bore).val()
    cap = (plane(.23).rect(3.20, 2.35).extrude(.75)
           .edges("|Z").fillet(.24).edges(">Z").fillet(.14))
    dot = plane(.975, -.91, -.58).circle(.085).extrude(.005)
    yield "index", dot.val()
    yield "coating", cap.cut(dot).val()
    for x in (-1.364, -.542):
        for y in (-.8375, .8375):
            yield "termination", plane(0, x, y).rect(.522, .725).extrude(.01).val()
    yield "termination", plane(0, .71).circle(1.625/2).circle(1.025/2).extrude(.01).val()
