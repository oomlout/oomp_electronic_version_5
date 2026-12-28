"""TDK VLF4012AT-2R2M1R5 outline for catalogue display. Millimetres, mounting face down."""
PART = "electronic_inductor_3_7_mm_x_3_5_mm_2_2_micro_henry_tdk_vlf4012at_2r2m1r5"
PACKAGE = "vlf4012at_2r2m1r5"
BOUNDS = [3.7,3.5,1.2]
PAGE = 1
MARKING = dict(policy="verified_literal", text="2R2", physical_aspect=True,
               maximum_width_mm=1.91, maximum_height_mm=0.59, rotation_degrees=90)
INK = ("plastic", [.55, .55, .53], .5)
MATERIALS = {
    "coating": ("plastic", [.060, .056, .060], .58),
    "termination": ("metal", [.74, .72, .68], .30),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, .12, 3.46, 3.50, .94).edges("|Z").chamfer(.94)
    yield "coating", body.val()
    cap = cq.Workplane("XY", origin=(0, 0, 1.06)).circle(1.56).extrude(.14)
    yield "coating", cap.edges(">Z").fillet(.04).val()
    for side in (-1, 1):
        shoe = box(side*1.48, 0, 0, .74, 1.34, .12)
        fold = box(side*1.79, 0, .12, .12, 1.34, .53)
        yield "termination", shoe.union(fold).edges("|Y").fillet(.025).val()
