"""Microchip DS22005B pp. 23–24, MF 10-lead DFN. Top view, pin one upper left."""
PART = "electronic_ic_power_management_battery_charger_ic_dfn_10_microchip_mcp73833t_ami_mf"
PACKAGE = "mcp73833t_ami_mf"
BOUNDS = [3., 3., .90]
PAGE = 23
MARKING = dict(policy="verified_literal", text="AAAA", maximum_width_mm=1.45,
               maximum_height_mm=.36, rotation_degrees=270, offset_x_mm=.59)
INK = ("plastic", [.45, .42, .36], .49)
MATERIALS = {
    "coating": ("plastic", [.022, .021, .023], .46),
    "termination": ("metal", [.73, .72, .67], .32),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Rotate the datasheet view clockwise for the KiCad footprint orientation.
    body = box(0, 0, .02, 3., 3., .88).edges("|Z").fillet(.04).edges(">Z").fillet(.035)
    for sign in (-1, 1):
        for i in range(-2, 3):
            contact = box(1.30*sign, i*.50, 0, .40, .25, .18).edges("|Z").fillet(.017)
            body = body.cut(contact)
            yield "termination", contact.val()
    yield "termination", box(0, 0, 0, 1.58, 2.35, .02).edges("|Z").fillet(.035).val()
    dot = cq.Workplane("XY", origin=(-.99, 1.15, .889)).circle(.11).extrude(.011)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
