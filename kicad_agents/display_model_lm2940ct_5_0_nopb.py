"""TI NDE0003B. Free package lying on the grounded tab with straight leads."""
PART = "electronic_ic_power_management_linear_voltage_regulator_5_volt_to_220_3_texas_instruments_lm2940ct_5_0_nopb"
PACKAGE = "lm2940ct_5_0_nopb"
BOUNDS = [28.7, 10.16, 4.57]
PAGE = 22
MARKING = dict(policy="verified_literal", text="LM2940CT\n-5.0 P+", physical_aspect=True,
               maximum_width_mm=6.8, maximum_height_mm=3.6, offset_x_mm=-3.68, rotation_degrees=90)
INK = ("plastic", [.49, .46, .44], .42)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": ("plastic", [.009, .008, .010], .55),
}


def solids():
    import cadquery as cq

    def rect(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    tab = rect(6.95, 0, 0, 13.9, 10.16, 1.27).edges("|Z").fillet(.13)
    hole = cq.Workplane("XY", origin=(2.79, 0, -.05)).circle(1.92).extrude(1.37)
    yield "termination", tab.cut(hole).val()
    body = (rect(10.67, 0, 1.27, 8.64, 10.16, 3.3).edges(">Z").chamfer(.21)
            .union(rect(14.445, 0, .10, 1.09, 10.16, 1.17)))
    dot = cq.Workplane("XY", origin=(13.06, -2.82, 4.49)).circle(.61).extrude(.08)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
    for y in (-2.54, 0, 2.54):
        shoulder = rect(16.83, y, 2.48, 3.68, 1.31, .38)
        lead = rect(23.685, y, 2.48, 10.03, .81, .38).edges(">X and |Z").chamfer(.18)
        yield "termination", shoulder.union(lead).val()
