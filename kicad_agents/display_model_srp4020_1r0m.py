"""Bourns SRP4020 rev 04/10, one microhenry, historical order."""
PART = "electronic_inductor_4_8_mm_x_4_mm_1_micro_henry_bourns_srp4020_1r0m"
PACKAGE = "srp4020"
PAGE = 1
BOUNDS = [4.8, 4., 2.]
MARKING = dict(policy="verified_literal", text="1R0",
               maximum_width_mm=1.85, maximum_height_mm=.76)
INK = ("plastic", [.095, .065, .04], .54)
MATERIALS = {"coating": ("plastic", [.33, .28, .25], .60),
             "termination": ("metal", [.73, .71, .68], .31)}


def solids():
    import cadquery as cq

    core = (cq.Workplane("XY", origin=(0, 0, .16)).rect(4., 4.).extrude(1.84)
            .edges("|Z").fillet(.22).edges("not |Z").fillet(.065))
    yield "coating", core.val()
    for s in (-1, 1):
        foot = cq.Workplane("XY", origin=(s*2., 0, .08)).box(.8, .6, .16)
        bend = cq.Workplane("XY", origin=(s*2.32, 0, .40)).box(.16, .6, .80)
        joint = cq.Workplane("XY", origin=(s*2.17, 0, .72)).box(.46, .6, .16)
        yield "termination", foot.union(bend).union(joint).edges("|Y").fillet(.052).val()
