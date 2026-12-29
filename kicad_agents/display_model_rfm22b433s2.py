"""HopeRF RFM22B-S2 p.65, ANT upper left. Layout from WRL-10154 and SOS."""
PART = "electronic_module_rf_hoperf_rfm22b_433_s2"
PACKAGE = "rfm22b_s2"
BOUNDS = [16., 16., 1.9]
PAGE = 65
MARKING = dict(policy="verified_literal", text="RF22S", physical_aspect=True,
               maximum_width_mm=2.76, maximum_height_mm=.62, rotation_degrees=180,
               offset_x_mm=-1., offset_y_mm=-4.67)
INK = ("plastic", [.45, .44, .41], .48)
MATERIALS = {
    "substrate": ("plastic", [.012, .127, .049], .37),
    "coating": ("plastic", [.016, .015, .019], .51),
    "termination": ("metal", [.84, .53, .14], .32),
    "metal_cap": ("metal", [.66, .59, .45], .36),
    "solder": ("metal", [.67, .64, .60], .38),
    "ceramic": ("plastic", [.45, .32, .21], .48),
    "chip": ("plastic", [.025, .021, .024], .49),
    "legend": ("plastic", [.83, .82, .76], .51),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    board = box(0, 0, .01, 16, 16, .98)
    cuts = []
    for sign in (-1, 1):
        for y in range(-7, 8, 2):
            copper = box(sign * 7.5, y, 0, 1., 1.3, 1.)
            cuts.append(copper.val())
            drill = cq.Workplane("XY", origin=(sign * 8., y, 0)).circle(.5).extrude(1)
            yield "termination", copper.cut(drill).val()
    yield "substrate", board.cut(cq.Compound.makeCompound(cuts)).val()
    radio = box(-1., -4.15, .99, 4., 4., .91).edges().fillet(.08)
    dot = cq.Workplane("XY", origin=(.37, -2.82, 1.88)).circle(.17).extrude(.02)
    yield "coating", radio.cut(dot).val()
    yield "pin_indicator", dot.val()
    for s in (-1, 1):
        for n in range(5):
            u = (n - 2) * .65
            yield "solder", box(-1. + u, -4.15 + s * 2.12, .99, .28, .24, .14).val()
            yield "solder", box(-1. + s * 2.12, -4.15 + u, .99, .24, .28, .14).val()
    for y in (-4.48, 4.90):
        yield "termination", box(3.84, y, .99, 1.25, 3.55, .016).val()
    yield "chip", box(3.84, .75, .99, 3.2, 5., .36).val()
    yield "termination", box(3.84, .75, 1.35, 3.2, 5., .08).edges("|Z").fillet(.32).val()
    yield "metal_cap", box(3.84, .75, 1.43, 3., 4.8, .47).edges("|Z").fillet(.31).edges(">Z").fillet(.08).val()
    yield "chip", box(-3.57, 3.18, .99, 1.45, 2.12, .68).val()
    for x in (-4.49, -2.65):
        for y in (2.53, 3.18, 3.83):
            yield "solder", box(x, y, .99, .43, .29, .24).val()
    for j, (x, ys) in enumerate([
            (-5.95, (6.8, 5.76, 4.72, 3.68, 2.64, 1.6, .56, -4.29, -5.36, -6.44)),
            (-4.2, (6.8, 5.76, .85, -.24, -4.29, -5.36, -6.44)),
            (-2.39, (6., 5., .69, -.38)), (-.62, (6.91, 5.89, 4.88, 3.86, 2.84, 1.8, .75, -.39)),
            (1.02, (6.91, 5.89, 4.88, 3.86, 2.84, 1.8, .75, -.39))]):
        for k, y in enumerate(ys):
            yield "solder", box(x, y, .99, 1.4, .68, .41).edges("|Z").fillet(.05).val()
            role = "chip" if (k + j) % 3 == 0 else "ceramic"
            yield role, box(x, y, 1.4, .86, .68, .04).val()
    for text, x, y, angle in [("U1", -1., -7.35, 180), ("X2", 2.51, 4.61, 90)]:
        label = cq.Workplane("XY").text(text, .78, .017, font="Arial", kind="bold")
        yield "legend", label.rotate((0, 0, 0), (0, 0, 1), angle).translate((x, y, .99)).val()
