"""WE-TVS 824012823. Drawing p. 1. Routing contacts follow the bottom view."""
PART = "electronic_diode_tvs_array_dfn1210_6_wurth_elektronik_824012823"
PACKAGE = "dfn1210_6"
PAGE = 1
BOUNDS = [1.2, 1., .45]
MARKING = dict(policy="verified_literal", text="1", maximum_width_mm=.21,
               maximum_height_mm=.29, physical_aspect=True)
INK = ("plastic", [.46, .44, .39], .49)
MATERIALS = {"coating": ("plastic", [.019, .019, .021], .45),
             "termination": ("metal", [.71, .69, .66], .31),
             "pin_indicator": ("plastic", [.42, .40, .37], .49)}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .02)).rect(1.2, 1.)
            .extrude(.43).edges(">Z").fillet(.014))
    for x in (-.4, 0, .4):
        for s in (-1, 1):
            indexed = s == -1 and x < 0
            length = .438 if indexed else .35
            pad = cq.Workplane("XY", origin=(x, s*(.5-length/2), 0)).rect(.2, length).extrude(.125)
            if indexed:
                pad = pad.edges("|Z and >Y and <X").chamfer(.10)
            body = body.cut(pad)
            yield "termination", pad.val()
    dot = cq.Workplane("XY", origin=(-.40, -.205, .443)).circle(.055).extrude(.007)
    yield "pin_indicator", dot.val()
    yield "coating", body.cut(dot).val()
