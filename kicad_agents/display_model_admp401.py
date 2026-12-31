"""Analog Devices ADMP401 Fig. 11. Display-only lid and index relief."""
PART = "electronic_sensor_microphone_analog_bottom_port_lga_6_analog_devices_admp401acez_rl"
PACKAGE = "admp401"
PAGE = 11
BOUNDS = [4.72, 3.76, 1.]
MATERIALS = {"shield": ("metal", [.54, .54, .53], .36),
             "substrate": ("plastic", [.040, .051, .045], .51),
             "pin_indicator": ("plastic", [.013, .013, .011], .45),
             "termination": ("metal", [.82, .48, .12], .33)}


def solids():
    import cadquery as cq

    def box(w, d, z, h):
        return cq.Workplane("XY", origin=(0, 0, z)).box(w, d, h, centered=(True, True, False))

    cap = box(4.10, 3.14, .27, .73).edges("|Z").fillet(.56).edges(">Z").fillet(.31)
    dot = cq.Workplane("XY", origin=(1.39, .945, .99)).circle(.18).extrude(.01)
    yield "pin_indicator", dot.val()
    yield "shield", cap.cut(dot).val()
    port = cq.Workplane("XY", origin=(-.94, 0, 0))
    substrate = box(4.72, 3.76, .03, .24)
    yield "substrate", substrate.cut(port.circle(.125).extrude(.28)).val()
    yield "termination", port.circle(.84).circle(.55).extrude(.03).val()
    for x, ys, radius in ((1.68, (-1.2, 0, 1.2), .45), (-1.73, (-1.27, 1.27), .35)):
        for y in ys:
            yield "termination", cq.Workplane("XY", origin=(x, y, 0)).circle(radius).extrude(.03).val()
