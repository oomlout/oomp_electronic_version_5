"""YJYCOIN YSMC0420V outline, dimensions in millimetres."""
PART = "electronic_inductor_4_mm_x_4_mm_4_7_micro_henry_yjycoin_ysmc0420v_4r7m"
PACKAGE = "ysmc0420v_4r7m"
BOUNDS = [4., 4., 2.]
PAGE = 1
MARKING = dict(policy="verified_literal", text="4R7", physical_aspect=True,
               maximum_width_mm=2.27, maximum_height_mm=.73)
INK = ("plastic", [.012, .013, .015], .50)
MATERIALS = {
    "coating": ("plastic", [.055, .052, .052], .58),
    "termination": ("metal", [.68, .67, .65], .41),
}


def solids():
    import cadquery as cq

    core = cq.Workplane("XY", origin=(0,0,.047)).rect(4,4).extrude(1.953)
    yield "coating", core.edges("|Z").fillet(.19).edges(">Z").fillet(.086).val()
    for x in (-1.4,1.4):
        pad = cq.Workplane("XY", origin=(x,0,0)).rect(1.2,4).extrude(.047)
        yield "termination", pad.edges("|Z").fillet(.19).edges("<Z").fillet(.014).val()
