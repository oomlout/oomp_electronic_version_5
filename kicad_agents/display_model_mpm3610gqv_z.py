"""MPS MPM3610 Rev. 1.01 pp. 2 and 23. Integrated buck module."""
PART = "electronic_ic_power_management_buck_module_qfn_20_monolithic_power_systems_mpm3610gqv_z"
PACKAGE = "mpm3610gqv_z"
BOUNDS = [3, 5, 1.6]
PAGE = 2
MARKING = dict(policy="verified_literal", text="MP\n3610\nM", physical_aspect=True,
               maximum_width_mm=1.75, maximum_height_mm=.46,
               text_regions_mm=[["MP",-.43,1.12,.87,.4],["3610",0,.45,1.75,.4],
                                ["M",.65,-.9,.44,.41]])
INK = ("plastic", [.55, .52, .48], .47)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def land(x, y, w, d):
        return cq.Workplane("XY", origin=(x, y, 0)).box(w, d, .2, centered=(True, True, False))

    body = cq.Workplane("XY", origin=(0, 0, .025)).box(3, 5, 1.575, centered=(True, True, False))
    body = body.edges("|Z").fillet(.04).edges(">Z").fillet(.03)
    pads = []
    for sign in (-1, 1):
        for x, length in ((.25, .8), (.75, .4), (1.25, .4)):
            pads.append(land(sign*x, 2.5-length/2, .25, length))
        for y, length in ((1.55, .45), (.9, .8), (.25, .8)):
            pads.append(land(sign*(1.5-length/2), y, length, .25))
        pad = land(sign*1., -1.25, .6, 1.95)
        for y in (-.4, -1.25, -2.10):
            pad = pad.union(land(sign*1.35, y, .30, .25))
        pads.extend([pad, land(.25*sign, .575, .25, .40)])
    for p in pads:
        body = body.cut(p)
        yield "termination", p.val()
    dot = cq.Workplane("XY", origin=(-.96, 1.91, 1.59)).circle(.16).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
