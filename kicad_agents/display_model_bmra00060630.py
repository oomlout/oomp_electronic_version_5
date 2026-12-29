"""Pulse BMRA00060630 §§6–8, 6.8 µH row at maximum height."""
PART = "electronic_inductor_7_3_mm_x_6_6_mm_6_8_micro_henry_pulse_electronics_bmra000606306r8ma1"
PACKAGE = "bmra00060630"
PAGE = 3
BOUNDS = [6.95, 6.6, 3.]
MARKING = dict(policy="verified_literal", text="6R8",
               maximum_width_mm=3.45, maximum_height_mm=1.55)
MATERIALS = {"coating": ("plastic", [.35, .32, .31], .63),
             "termination": ("metal", [.67, .66, .62], .32)}


def solids():
    import cadquery as cq

    core = (cq.Workplane("XY", origin=(0, 0, .15)).rect(6.65, 6.6).extrude(2.85)
            .edges("|Z").fillet(.38).edges("not |Z").fillet(.10))
    yield "coating", core.val()
    for s in (-1, 1):
        base = cq.Workplane("XY", origin=(s * 2.675, 0, .075)).box(1.6, 3., .15)
        side = cq.Workplane("XY", origin=(s * 3.4, 0, .79)).box(.15, 3., 1.58)
        terminal = base.union(side).edges("|Y").fillet(.055)
        yield "termination", terminal.val()
