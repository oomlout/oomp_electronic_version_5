"""Samtec TSM-110-01-L-SV, drawing CG. Top view, rightmost terminal is 1."""
PART = "electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_10_pin_male_samtec_tsm_110_01_l_sv"
PACKAGE = "tsm_110_01_l_sv"
PAGE = 1
BOUNDS = [25.4, 5.28, 9.65]
MATERIALS = {"coating": ("plastic", [.017, .017, .019], .39),
             "termination": ("metal", [.67, .65, .62], .31),
             "post": ("metal", [.84, .54, .16], .24)}


def solids():
    import cadquery as cq

    for i in range(10):
        x = (4.5 - i) * 2.54
        base = (cq.Workplane("XY", origin=(x, 0, 1.27)).rect(2.54, 2.54)
                .extrude(2.54).edges("|Z").chamfer(.23))
        yield "coating", base.val()
        post = (cq.Workplane("XY", origin=(x, 0, 3.81)).rect(.64, .64)
                .extrude(5.84).edges(">Z").chamfer(.19).edges("|Z").fillet(.025))
        yield "post", post.val()
        bend = (cq.Workplane("YZ", origin=(x-.32, 0, 0)).moveTo(-.32, 1.27)
                .lineTo(-.32, .83).threePointArc((-.077, .243), (.51, 0))
                .lineTo(2.64, 0).lineTo(2.64, .64).lineTo(.51, .64)
                .threePointArc((.376, .696), (.32, .83)).lineTo(.32, 1.27)
                .close().extrude(.64))
        if i % 2 == 0:
            bend = bend.mirror("XZ")
        yield "termination", bend.val()
