"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_inductor_2_4_mm_x_2_4_mm_2_2_micro_henry_taiyo_yuden_nrh2412t2r2mngh"
PACKAGE = "nrh2412t2r2mngh"
BOUNDS = [2.4, 2.4, 1.2]
PAGE = 1
MATERIALS = {
    'coating': ('plastic', [0.066, 0.059, 0.077], 0.63),
    'core': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'dot': ('plastic', [0.46, 0.46, 0.48], 0.51),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    # Flats run parallel to the two termination strips.
    yield "coating", box(0,0,.94,2.4,2.4,.25).edges("|Z").chamfer(.60).edges(">Z").fillet(.032).val()
    yield "coating", box(0,0,.05,2.38,1.92,.24).edges("|Z").fillet(.11).val()
    yield "core", box(0,0,.29,2.08,1.81,.65).edges("|Z").fillet(.49).val()
    for side in (-1,1):
        yield "termination", box(side*.9,0,0,.6,1.45,.05).edges("|Z").fillet(.05).val()
        yield "termination", box(side*1.19,0,.05,.02,1.45,.17).val()
    yield "dot", disc(-.4,0,1.19,.28,.01).val()
