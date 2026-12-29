"""Coilcraft 745-3 with the XFL4020-152MEC winding-start stripe."""
PART = "electronic_inductor_4_mm_x_4_mm_1_5_micro_henry_coilcraft_xfl4020_152mec"
PACKAGE = "xfl4020"
PAGE = 3
BOUNDS = [4., 4., 2.1]
MATERIALS = {"coating": ("plastic", [.21, .19, .17], .60),
             "termination": ("metal", [.69, .67, .63], .29),
             "legend": ("plastic", [.92, .90, .85], .43)}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .10)).rect(4., 4.).extrude(1.994)
            .edges("|Z").fillet(.14).edges("not |Z").fillet(.056))
    yield "coating", body.val()
    for s in (-1, 1):
        foot = cq.Workplane("XY", origin=(1.195*s, 0, 0)).rect(.82, 3.25).extrude(.10)
        yield "termination", foot.edges("|Z").fillet(.055).val()
    yield "legend", cq.Workplane("XY", origin=(1.43, 0, 2.094)).rect(.13, 2.89).extrude(.006).val()
    for x, label in ((.43, "C"), (-.83, "152")):
        plane = cq.Plane(origin=(x, 0, 2.094), xDir=(0, -1, 0), normal=(0, 0, 1))
        ink = cq.Workplane(plane).text(label, 1.37, .006, font="Arial", kind="bold", combine=False)
        for char in ink.val().Solids():
            yield "legend", char
