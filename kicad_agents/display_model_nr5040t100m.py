"""Taiyo Yuden NR5040T100M. Recessed winding between ferrite plates."""
PART = "electronic_inductor_5_mm_x_5_mm_10_micro_henry_taiyo_yuden_nr5040t100m"
PACKAGE = "nr5040t100m"
PAGE = 4
BOUNDS = [4.9, 4.9, 4.1]
MATERIALS = {"coating": ("plastic", [.061, .056, .074], .59),
             "termination": ("metal", [.74, .72, .68], .30),
             "legend": ("plastic", [.64, .62, .66], .54)}


def solids():
    import cadquery as cq

    for z, height in ((.18, .79), (3.16, .934)):
        plate = cq.Workplane("XY", origin=(0, 0, z)).rect(4.9, 4.9).extrude(height)
        yield "coating", plate.edges("|Z").chamfer(.94).edges("not |Z").fillet(.07).val()
    coil = cq.Workplane("XY", origin=(0, 0, .97)).circle(2.28).extrude(2.19)
    yield "coating", coil.edges().fillet(.16).val()
    for side in (-1, 1):
        foot = cq.Workplane("XY", origin=(side*1.85, 0, 0)).rect(1.2, 3.3).extrude(.18)
        yield "termination", foot.edges("|Z").fillet(.07).val()
    plane = cq.Workplane("XY", origin=(0, .39, 4.094))
    for glyph in plane.text("100", 1.82, .006, font="Arial", combine=False).val().Solids():
        yield "legend", glyph
    bar = cq.Workplane("XY", origin=(0, -.91, 4.094)).rect(2.79, .39).extrude(.006)
    yield "legend", bar.val()
