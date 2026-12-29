"""Milliohm HoLLR2512 Ho-A0 p.2. Legend from C2994624 front."""
PART = "electronic_resistor_2512_0_015_ohm_milliohm_hollr2512_2w_15mr_1"
PACKAGE = "hollr2512"
PAGE = 2
BOUNDS = [6.4, 3.2, .90]
MARKING = dict(policy="verified_literal", text="R015",
               maximum_width_mm=3.28, maximum_height_mm=1.24)
MATERIALS = {"coating": ("plastic", [.048, .043, .046], .62),
             "termination": ("metal", [.76, .72, .68], .29)}


def solids():
    import cadquery as cq

    core = cq.Workplane("XY", origin=(0, 0, .45)).box(4.60, 3.2, .90)
    yield "coating", core.edges().fillet(.045).val()
    for side in (-1, 1):
        contact = cq.Workplane("XY", origin=(side * 2.75, 0, .40)).box(.9, 3.2, .80)
        yield "termination", contact.edges().fillet(.063).val()
