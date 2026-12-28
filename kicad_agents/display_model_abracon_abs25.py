"""Abracon ABS25 outline page 2, leads 1 and 4 on the bevel end."""
PART = "electronic_crystal_8038_surface_mount_4_pin_32_768_khz_12_5_pf_50000_ohm_esr_abracon_abs25_32_768khz_t"
PACKAGE = "abracon_abs25"
BOUNDS = [8., 3.8, 2.5]
PAGE = 2
MARKING = dict(policy="illustrative_literal", text="32", maximum_width_mm=1.24,
               maximum_height_mm=.71, physical_aspect=True, offset_x_mm=-1.)
INK = ("plastic", [.39, .37, .34], .54)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .021], .49),
    "ceramic": ("plastic", [.032, .031, .034], .41),
    "termination": ("metal", [.66, .65, .63], .30),
}


def solids():
    import cadquery as cq

    base = cq.Workplane("XY", origin=(0, 0, .17)).box(8., 3.38, .82, centered=(True, True, False))
    yield "ceramic", base.edges("|Z").fillet(.08).edges("<Z").fillet(.042).val()
    # The short, sloped end identifies the resonator end. Faces taper to the lid.
    cap = (cq.Workplane("XY", origin=(0, 0, .99)).rect(8., 3.38)
           .workplane(offset=1.51).center(.34, 0).rect(6.98, 2.53).loft(ruled=True))
    yield "coating", cap.edges(">Z").fillet(.055).val()
    for x in (-2.75, 2.75):
        terminal = (cq.Workplane("YZ", origin=(x-.25, 0, 0))
                    .moveTo(1.64, 1.045).lineTo(1.72, 1.045)
                    .radiusArc((1.90, .865), .18).lineTo(1.90, .235)
                    .radiusArc((1.665, 0), .235).lineTo(.98, 0)
                    .lineTo(.98, .105).lineTo(1.665, .105)
                    .radiusArc((1.795, .235), -.13).lineTo(1.795, .865)
                    .radiusArc((1.72, .94), -.075).lineTo(1.64, .94)
                    .close().extrude(.50))
        yield "termination", terminal.val()
        yield "termination", terminal.mirror("XZ").val()
