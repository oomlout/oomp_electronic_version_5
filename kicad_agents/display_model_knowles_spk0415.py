"""Knowles SPK0415HM4H-B Rev E, pp. 7–9. Top port towards +Y."""
PART = "electronic_sensor_microphone_digital_pdm_top_port_lga_8_knowles_spk0415hm4h_b"
PACKAGE = "spk0415hm4h_b"
BOUNDS = [3., 4., 1.06]
PAGE = 9
MARKING = dict(policy="verified_literal", text="S", physical_aspect=True,
               maximum_width_mm=.26, maximum_height_mm=.33, rotation_degrees=270,
               offset_x_mm=.24, offset_y_mm=.03)
INK = ("plastic", [.16, .105, .048], .45)
MATERIALS = {
    "ceramic": ("plastic", [.085, .043, .028], .42),
    "coating": ("metal", [.83, .59, .29], .32),
    "termination": ("metal", [.85, .68, .35], .28),
    "cavity": ("plastic", [.009, .006, .004], .55),
}


def solids():
    import cadquery as cq

    def plane(z, x=0., y=0.):
        return cq.Workplane("XY", origin=(x, y, z))

    yield "ceramic", plane(.01).rect(3., 4.).extrude(.36).val()
    shell = (plane(.37).rect(2.65, 3.64).extrude(.69)
             .edges("|Z").fillet(.28).edges(">Z").fillet(.25))
    port = plane(.42, 0, .58).circle(.325).extrude(.7)
    yield "coating", shell.cut(port).val()
    yield "cavity", plane(.42, 0, .58).circle(.325).extrude(.36).val()
    for side in (-1, 1):
        for row in (-.675, .675):
            yield "termination", plane(0, .425*side, row).rect(.45, .95).extrude(.01).val()
        yield "termination", plane(0, 1.275*side, 0).rect(.45, 2.30).extrude(.01).val()
        yield "termination", plane(0, 0, 1.775*side).rect(1.30, .45).extrude(.01).val()
