"""FDMA1024NZ package drawing, top view with pin 1 lower left."""
PART = "electronic_transistor_microfet_2_mm_x_2_mm_6_mosfet_dual_n_channel_enhancement_mode_20_volt_onsemi_fdma1024nz"
PACKAGE = "fdma1024nz"
BOUNDS = [2., 2., .75]
PAGE = 1
MARKING = dict(policy="verified_literal", text="024", physical_aspect=True,
               maximum_width_mm=.81, maximum_height_mm=.28, offset_x_mm=.25)
INK = ("plastic", [.53, .51, .46], .46)
MATERIALS = {
    "coating": ("plastic", [.021, .019, .018], .46),
    "termination": ("metal", [.70, .68, .64], .33),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "coating", box(0, 0, .025, 2, 2, .725).edges("|Z").fillet(.03).edges(">Z").fillet(.02).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-.70, -.71, .747)).circle(.088).extrude(.003).val()
    for s in (-1, 1):
        for x in (-.65, 0, .65):
            yield "termination", box(x, s*.8625, 0, .33, .275, .225).val()
        drain = box(s*.4975, 0, 0, .645, .86, .057)
        if s < 0:
            drain = drain.edges("|Z").edges("<X").edges("<Y").chamfer(.11)
        yield "termination", drain.val()
