"""DS2413P+ Nominal display model in millimetres."""
PART = "electronic_ic_interface_one_wire_gpio_tsoc_6_maxim_integrated_ds2413p_plus"
PACKAGE = "ds2413p_plus"
BOUNDS = [4.29, 3.94, 1.4]
PAGE = 1
MARKING = dict(policy="verified_literal", text="DS +\n2413", physical_aspect=True,
               maximum_width_mm=1.94,maximum_height_mm=1.17,rotation_degrees=90)
INK = ("plastic", [.47, .46, .42], .44)
MATERIALS = {
    "termination": ("metal", [.74, .71, .67], .32),
    "coating": ("plastic", [.021, .019, .025], .38),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w = 3.76
    _, d, h = BOUNDS
    body = box(0, 0, .36, w, d, h-.36).edges("|Z").fillet(.12).edges(">Z").chamfer(.075)
    index = cq.Workplane("XY", origin=(-w/2+.51,d/2-.52,h-.04)).circle(.22).extrude(.05)
    yield "coating", body.cut(index).val()
    for s in (-1, 1):
        for i in range(3):
            y = (i - 1)*1.27
            profile = [(1.88,1.05),(2.145,1.05),(2.145,.24),(1.905,0),(.889,0),
                       (.889,.18),(1.83,.18),(1.965,.315),(1.965,.87),(1.88,.87)]
            root = cq.Workplane("XZ", origin=(0,y+0.43/2,0))
            lead = root.polyline([(s*x, z) for x,z in profile]).close().extrude(0.43)
            yield "termination", lead.edges("|Y").fillet(.038).val()
