"""Exar 136-00091-01, five-terminal TO-263 BA. Leads toward -Y."""
PART = "electronic_ic_power_management_low_dropout_regulator_to_263_5_maxlinear_spx29302t5_l_tr"
PACKAGE = "spx29302t5_l_tr"
BOUNDS = [10, 15, 4.42]
PAGE = 4
MARKING = dict(policy="verified_literal", text="29302T5", physical_aspect=True,
               maximum_width_mm=6.4, maximum_height_mm=1.3, offset_y_mm=1.72)
INK = ("plastic", [.137, .133, .12], .54)
MATERIALS = {
    "coating": ("plastic", [.018, .016, .019], .49),
    "termination": ("metal", [.74, .72, .68], .31),
}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 1.875, .10)).rect(9.7, 8.95)
            .workplane(offset=2.26).rect(10, 9.25)
            .workplane(offset=2.06).rect(9.67, 8.92).loft(ruled=True))
    tab = cq.Workplane("XY", origin=(0, 3.65, 0)).box(9.4, 7.70, 1.28, centered=(True, True, False))
    tab = tab.edges("|Z").fillet(.24)
    pit = cq.Workplane("XY", origin=(0, -1.07, 4.30)).circle(.65).extrude(.14)
    yield "coating", body.cut(tab).cut(pit).val()
    yield "termination", tab.val()
    for i in range(-2, 3):
        lead = (cq.Workplane("YZ", origin=(1.7*i-.38, 0, 0))
                .polyline([(-2.75, 2.64), (-4.82, 2.64), (-5.24, .52), (-7.5, .52),
                           (-7.5, 0), (-4.79, 0), (-4.37, 2.12), (-2.75, 2.12)])
                .close().extrude(.76).edges("|X").fillet(.18))
        yield "termination", lead.val()
