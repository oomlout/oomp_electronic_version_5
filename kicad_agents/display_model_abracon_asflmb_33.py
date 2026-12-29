"""Abracon ASFLMB Rev I p. 7. Open standby runs the oscillator."""
PART = "electronic_oscillator_5032_surface_mount_4_pin_33_mhz_1_8_to_3_3_volt_lvcmos_abracon_asflmb_33_000mhz_ly_t"
PACKAGE = "abracon_asflmb_33"
PAGE = 7
BOUNDS = [5, 3.2, .85]
MATERIALS = {"resin": ("plastic", [.025, .022, .023], .46),
             "termination": ("metal", [.82, .58, .26], .33)}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .025)).box(5, 3.2, .825, centered=(True, True, False))
            .edges().fillet(.04))
    yield "resin", body.faces(">Z").workplane().center(-2.21, -1.31).hole(.2, .042).val()
    pad = [(-.6, -.45), (.6, -.45), (.6, .45), (-.6, .45)]
    for x in (-1.27, 1.27):
        for y in (-1.05, 1.05):
            points = pad
            if x < 0 and y < 0:
                points = [pad[0], pad[1], (.6, .25), (.4, .45), (-.7, .45), (-.7, .25), (-.6, .25)]
            yield "termination", cq.Workplane("XY", origin=(x, y, 0)).polyline(points).close().extrude(.025).val()
