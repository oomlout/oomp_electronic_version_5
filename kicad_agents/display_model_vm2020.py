"""Vesper VM2020 R0.0.1 p. 6, top view pin one at upper right."""
PART = "electronic_sensor_microphone_analog_bottom_port_lga_8_vesper_vm2020aa"
PACKAGE = "vm2020"
PAGE = 8
BOUNDS = [3.76, 2.95, 1.3]
MARKING = dict(policy="verified_literal", text="VM2020", rotation_degrees=270,
               offset_x_mm=-.08, maximum_width_mm=1.08, maximum_height_mm=.23,
               physical_aspect=True)
INK = ("plastic", [.16, .125, .095], .46)
MATERIALS = {
    "ceramic": ("plastic", [.103, .063, .048], .45),
    "coating": ("metal", [.78, .69, .51], .40),
    "termination": ("metal", [.89, .65, .22], .24),
    "index": INK,
}
LANDS = [(1, 1.35, .965, .65), (2, .25, 1.015, .46), (3, -1.39, 1.015, .46),
         (4, -1.39, -1.015, .46), (5, .25, -1.015, .46), (6, 1.35, -.965, .65),
         (7, 1.35, 0., .60)]


def solids():
    import cadquery as cq

    def plane(z, x=0, y=0):
        return cq.Workplane("XY", origin=(x, y, z))

    base = plane(.01).rect(3.76, 2.95).extrude(.25)
    yield "ceramic", base.cut(plane(0, -.75).circle(.125).extrude(.30)).val()
    cap = plane(.26).rect(3.46, 2.65).extrude(1.04).edges("|Z").fillet(.24).edges(">Z").fillet(.14)
    dot = plane(1.295, 1.26, .89).circle(.16).extrude(.005)
    yield "index", dot.val()
    yield "coating", cap.cut(dot).val()
    for _, x, y, d in LANDS:
        yield "termination", plane(0, x, y).circle(d/2).extrude(.01).val()
    yield "termination", plane(0, -.75).circle(.78).circle(.48).extrude(.01).val()
