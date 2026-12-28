"""IRLB8721PBF Nominal display model in millimetres."""
PART = "electronic_transistor_to_220_mosfet_n_channel_enhancement_mode_30_volt_infineon_irlb8721pbf"
PACKAGE = "irlb8721pbf"
BOUNDS = [10.16, 29.1, 4.45]
PAGE = 8
MARKING = dict(policy="verified_literal", text="IRLB8721", physical_aspect=True,
               maximum_width_mm=6.85,maximum_height_mm=1.16,offset_y_mm=4.86)
INK = ("plastic", [.47, .46, .42], .44)
MATERIALS = {
    "termination": ("metal", [.74, .71, .67], .32),
    "coating": ("plastic", [.021, .019, .025], .38),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    tab = box(0, 6.8, 0, 10.16, 15.5, 1.2).edges("|Z").fillet(.22)
    hole = cq.Workplane("XY", origin=(0, 11.60, 0)).circle(1.90).extrude(1.2)
    yield "termination", tab.cut(hole).val()
    case = box(0, 3.40, 1.2, 10.16, 8.70, 3.25).edges("|Z").fillet(.22)
    yield "coating", case.edges(">Z").chamfer(.18).val()
    for x in (-2.54, 0, 2.54):
        neck = box(x, -2.85, 2.18, 1.46, 3.8, .5)
        tail = box(x, -9.65, 2.18, .83, 9.80, .5)
        yield "termination", neck.union(tail).edges("|Z").fillet(.08).val()
