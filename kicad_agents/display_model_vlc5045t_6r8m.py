"""TDK VLC5045T-6R8M outline for catalogue display. Millimetres, mounting face down."""
PART = "electronic_inductor_5_mm_x_5_mm_6_8_micro_henry_tdk_vlc5045t_6r8m"
PACKAGE = "vlc5045t_6r8m"
BOUNDS = [5,5,4.5]
PAGE = 1
MARKING = dict(policy="illustrative_literal", text="6R8", physical_aspect=True,
               maximum_width_mm=2.55, maximum_height_mm=0.94, rotation_degrees=0)
INK = ("plastic", [.55, .55, .53], .5)
MATERIALS = {
    "coating": ("plastic", [.060, .056, .060], .58),
    "termination": ("metal", [.74, .72, .68], .30),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for z in (.27, 3.96):
        plate = cq.Workplane("XY", origin=(0, 0, z)).circle(2.26).extrude(.54)
        yield "coating", plate.edges().fillet(.065).val()
    drum = cq.Workplane("XY", origin=(0, 0, .81)).circle(2.02).extrude(3.15)
    yield "coating", drum.val()
    for side in (-1, 1):
        shoe = box(side*1.91, 0, 0, .74, 5., .27)
        tab = box(side*2.39, 0, .06, .22, 4.26, .18)
        yield "termination", shoe.union(tab).edges("|Z").fillet(.08).val()
