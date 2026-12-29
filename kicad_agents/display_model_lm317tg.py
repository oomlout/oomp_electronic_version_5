"""ON Semiconductor 221AB-01. Lying face up, tab left, leads right."""
PART = "electronic_ic_power_management_linear_regulator_adjustable_to_220_3_onsemi_lm317tg"
PACKAGE = "lm317tg"
BOUNDS = [28.6, 10., 4.45]
PAGE = 10
MARKING = dict(policy="verified_literal", text="LM\n317T", physical_aspect=True,
               maximum_width_mm=4.1, maximum_height_mm=3.2,
               offset_x_mm=-4.55, offset_y_mm=1.83, rotation_degrees=90)
INK = ("plastic", [.51, .49, .46], .42)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
}


def solids():
    import cadquery as cq

    def rect(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    tab = rect(6.95, 0, 0, 13.9, 10., 1.).edges("|Z").fillet(.12)
    hole = cq.Workplane("XY", origin=(2.79, 0, -.05)).circle(1.835).extrude(1.1)
    yield "termination", tab.cut(hole).val()
    body = rect(10.65, 0, 1., 8.90, 10., 3.45).edges(">Z").chamfer(.24)
    yield "coating", body.union(rect(14.50, 0, .10, 1.20, 10., .90)).val()
    for y in (-2.54, 0, 2.54):
        shoulder = rect(16.8, y, 2.14, 3.4, 1.32, .55)
        lead = rect(23.55, y, 2.14, 10.10, .76, .55).edges(">X and |Z").chamfer(.16)
        yield "termination", shoulder.union(lead).val()
