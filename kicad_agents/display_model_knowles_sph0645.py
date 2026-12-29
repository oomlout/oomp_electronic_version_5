"""Knowles SPH0645LM4H-B rev B pp. 9–10. Local +Y is the WS edge."""
PART = "electronic_sensor_microphone_digital_i2s_bottom_port_lga_6_knowles_sph0645lm4h_b"
PACKAGE = "sph0645lm4h_b"
BOUNDS = [2.65, 3.5, .98]
PAGE = 10
MARKING = dict(policy="verified_literal", text="S", physical_aspect=True,
               maximum_width_mm=.27, maximum_height_mm=.35, rotation_degrees=270,
               offset_x_mm=.18, offset_y_mm=.53)
INK = ("plastic", [.13, .14, .15], .45)
MATERIALS = {
    "ceramic": ("plastic", [.122, .049, .021], .44),
    "coating": ("metal", [.65, .65, .63], .37),
    "termination": ("metal", [.88, .64, .25], .25),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def plane(z, x=0., y=0.):
        return cq.Workplane("XY", origin=(x, y, z))

    # Reference the same substrate centre for cap, metal and port.
    base = plane(.01).box(2.65, 3.50, .27, centered=(True, True, False))
    bore = plane(0, 0, -.71).circle(.325 / 2).extrude(.30)
    yield "ceramic", base.cut(bore).val()
    cap = (plane(.28).box(2.30, 3.10, .70, centered=(True, True, False))
           .edges("|Z").fillet(.25).edges(">Z").fillet(.105))
    dot = plane(.974, -.77, 1.19).circle(.078).extrude(.006)
    yield "pin_indicator", dot.val()
    yield "coating", cap.cut(dot).val()
    for x, y in ((-.9, 1.364), (0., 1.364), (.9, 1.364), (-.9, .542), (.9, .542)):
        yield "termination", plane(0, x, y).rect(.60, .522).extrude(.01).val()
    ring = plane(0, 0, -.71).circle(1.625 / 2).circle(1.025 / 2).extrude(.01)
    yield "termination", ring.val()
