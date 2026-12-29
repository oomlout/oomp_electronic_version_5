"""ST LD1085 D²PAK/A. Preserve all three leads in the KiCad source.

KiCad 2025, CC-BY-SA 4.0 with library exception (see STEP header).
https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/master/Package_TO_SOT_SMD.3dshapes/TO-263-3_TabPin2.step
"""
PART = "electronic_ic_power_management_linear_voltage_regulator_adjustable_to_263_3_stmicroelectronics_ld1085d2m_r"
PACKAGE = "ld1085d2m_r"
PAGE = 25
BOUNDS = [15., 10., 4.42]
MARKING = dict(policy="verified_literal", text="LD1085", physical_aspect=True,
               maximum_width_mm=4.7, maximum_height_mm=1.1, rotation_degrees=270, offset_x_mm=2.4)
INK = ("plastic", [.137, .133, .12], .54)
MATERIALS = {
    "coating": ("plastic", [.018, .016, .019], .49),
    "termination": ("metal", [.74, .72, .68], .31),
}


def solids():
    import cadquery as cq
    from kicad_agents.display_render import digest
    from helper.three_d.kicad_step.step import locate_model

    path = locate_model("Package_TO_SOT_SMD.3dshapes/TO-263-3_TabPin2.step")
    if digest(path) != "f8d7f00ad233d49496cf0b53aca1891fcbc2d8d007dfe42465186627fedd54d0":
        raise ValueError("Review changes to KiCad D²PAK before material assignment")
    shapes = cq.importers.importStep(str(path)).solids().vals()
    for shape, volume in zip(shapes, [382.781, 78.676, 3.605, 3.605, 3.605], strict=True):
        if abs(shape.Volume() - volume) > .01:
            raise ValueError("Unexpected lead, tab or body geometry")
        yield "coating" if volume > 300 else "termination", shape
