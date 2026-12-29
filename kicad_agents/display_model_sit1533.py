"""SiTime SiT1533 rev 1.4 p. 10. Top view NC to left, GND at -Y."""
PART = "electronic_oscillator_2012_surface_mount_4_pin_32_768_khz_1_5_to_3_63_volt_lvcmos_sitime_sit1533ai_h4_dcc_32_768e"
PACKAGE = "sit1533_2012"
PAGE = 10
BOUNDS = [2., 1.2, .55]
MATERIALS = {"ceramic": ("plastic", [.026, .022, .035], .47),
             "termination": ("metal", [.64, .64, .61], .28),
             "pin_indicator": ("plastic", [.36, .32, .29], .45)}


def solids():
    import cadquery as cq

    def land(x, y, w, d):
        return (cq.Workplane("XY", origin=(x, y, .015)).box(w, d, .03)
                .edges("|Z").fillet(.042))

    body = cq.Workplane("XY", origin=(0, 0, .289)).box(2, 1.2, .518)
    yield "ceramic", body.edges("|Z").fillet(.04).edges(">Z").fillet(.016).val()
    key = cq.Workplane("XY", origin=(-.65, 0, -.01)).circle(.10).extrude(.05)
    yield "termination", land(-.8, 0, .3, 1.).cut(key).val()
    yield "termination", land(.8, 0, .3, 1.).val()
    yield "termination", land(-.1, -.37, .2, .34).val()
    yield "termination", land(.1, .37, .2, .34).val()
    yield "pin_indicator", cq.Solid.makeCylinder(.043, .002, (-.89, -.49, .548))
