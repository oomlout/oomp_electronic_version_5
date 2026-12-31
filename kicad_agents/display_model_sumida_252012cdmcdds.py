"""252012CDMCDDS, display only. Sumida 2020-10-08, p. 1."""
PART = "electronic_inductor_2_5_mm_x_2_mm_2_2_micro_henry_sumida_252012cdmcdds_2r2mc"
PACKAGE = "sumida_252012cdmcdds"
BOUNDS = [2.5, 2., 1.2]
PAGE = 1
MATERIALS = {
    "coating": ("plastic", [.077, .074, .073], .56),
    "termination": ("metal", [.71, .71, .68], .30),
}


def solids():
    import cadquery as cq
    # Side wrap and corner finish are illustrative per the package side view.
    body = cq.Workplane("XY").box(2.46, 2, 1.16).translate((0, 0, .62))
    yield "coating", body.edges("|Z").chamfer(.063).edges("not |Z").chamfer(.014).val()
    for s in (-1, 1):
        terminal = cq.Workplane("XY").box(.60, 1.90, .04).translate((s * .95, 0, .02))
        wall = cq.Workplane("XY").box(.02, 1.90, .35).translate((s * 1.24, 0, .215))
        yield "termination", terminal.union(wall).val()
