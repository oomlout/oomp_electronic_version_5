"""GP8403-TC50-EW Nominal display model in millimetres."""
PART = "electronic_ic_converter_digital_to_analog_esop_10_ep_guestgood_gp8403_tc50_ew"
PACKAGE = "gp8403_tc50_ew"
BOUNDS = [6, 4.9, 1.5]
PAGE = 11
MARKING = dict(policy="verified_literal", text="GP8403", physical_aspect=True,
               maximum_width_mm=3.15,maximum_height_mm=.63,rotation_degrees=270,offset_x_mm=-.43)
INK = ("plastic", [.47, .46, .42], .44)
MATERIALS = {
    "termination": ("metal", [.74, .71, .67], .32),
    "coating": ("plastic", [.021, .019, .025], .38),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w = 3.9
    _, d, h = BOUNDS
    body = box(0, 0, .1, w, d, h-.1).edges("|Z").fillet(.12).edges(">Z").chamfer(.075)
    index = cq.Workplane("XY", origin=(-w/2+.51,d/2-.52,h-.04)).circle(.22).extrude(.05)
    yield "coating", body.cut(index).val()
    yield "termination", box(0, 0, 0, 2.1, 3.3, .10).val()
    for s in (-1, 1):
        for i in range(5):
            y = (i - 2)*1
            profile = [(1.95,.91),(2.34,.91),(2.53,.20),(3,.20),(3,0),(2.38,0),(2.19,.71),(1.95,.71)]
            root = cq.Workplane("XZ", origin=(0,y+0.35/2,0))
            lead = root.polyline([(s*x, z) for x,z in profile]).close().extrude(0.35)
            yield "termination", lead.edges("|Y").fillet(.038).val()
