"""LM317MABDTG Nominal display model in millimetres."""
PART = "electronic_ic_power_management_linear_regulator_adjustable_to_252_2_onsemi_lm317mabdtg"
PACKAGE = "lm317mabdtg"
BOUNDS = [6.5, 9.9, 2.32]
PAGE = 11
MARKING = dict(policy="verified_literal", text="317ABG", physical_aspect=True,
               maximum_width_mm=4.12,maximum_height_mm=.79,offset_y_mm=.45)
INK = ("plastic", [.47, .46, .42], .44)
MATERIALS = {
    "termination": ("metal", [.74, .71, .67], .32),
    "coating": ("plastic", [.021, .019, .025], .38),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    tab = box(0, 2.33, 0, 5.4, 5.24, .5).edges("|Z").fillet(.13)
    yield "termination", tab.val()
    case = box(0, .84, .02, 6.5, 6.22, 2.30).edges("|Z").fillet(.14).edges(">Z").chamfer(.09)
    yield "coating", case.cut(tab).val()
    yield "termination", box(0, -2.67, .94, .99, .8, .50).val()
    for x in (-2.28, 2.28):
        line = [(-2.27,1.44), (-3.48,1.44), (-3.9,.50), (-4.95,.50), (-4.95,0),
                (-3.58,0), (-3.16,.94), (-2.27,.94)]
        yield "termination", cq.Workplane("YZ", origin=(x-.495,0,0)).polyline(line).close().extrude(.99).val()
