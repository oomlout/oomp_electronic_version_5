"""NIC NPIS LS p. 1 case 43, family photo. Waist profile estimated."""
PART = "electronic_inductor_4_mm_x_4_mm_4_7_micro_henry_nic_components_npis43ls4r7mtrf"
PACKAGE = "npis43ls"
PAGE = 1
BOUNDS = [4., 4., 3.]
MARKING = dict(policy="verified_literal", text="4R7", physical_aspect=True,
               maximum_width_mm=2.44, maximum_height_mm=1.05)
INK = ("plastic", [.006, .006, .007], .60)
MATERIALS = {"coating": ("plastic", [.035, .034, .037], .52),
             "shield": ("plastic", [.015, .015, .017], .52),
             "termination": ("metal", [.55, .53, .50], .44)}


def solids():
    import cadquery as cq

    def slab(z, w, d, h):
        return cq.Workplane("XY", origin=(0, 0, z)).box(w, d, h, centered=(True, True, False))

    for x in (-1.525, 1.525):
        yield "termination", slab(0, .95, 2.1, .10).edges("|Z").fillet(.09).translate((x, 0, 0)).val()
    for z in (.10, 2.50):
        a = slab(z, 4, 4, .50).edges("|Z").chamfer(.7)
        for x in (-2., 2.):
            for y in (-1.34, 1.34):
                a = a.cut(cq.Workplane("XY", origin=(x, y, z)).circle(.26).extrude(.55))
        yield "coating", a.edges("#Z").fillet(.035).val()
    yield "shield", slab(.60, 3.65, 3.65, 1.90).edges("|Z").fillet(1.12).edges("#Z").fillet(.17).val()
