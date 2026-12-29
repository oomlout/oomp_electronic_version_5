"""Samtec TSM-120-01-L-DV. Pin 1 at X -24.13 and Y -1.27 in display axes."""
PART = "electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_male_samtec_tsm_120_01_l_dv"
PACKAGE = "tsm_120_01_l_dv"
PAGE = 1
BOUNDS = [50.8, 7.7, 9.65]
MATERIALS = {"coating": ("plastic", [.017, .017, .019], .39),
             "termination": ("metal", [.67, .65, .62], .31),
             "post": ("metal", [.84, .54, .16], .24)}


def solids():
    import cadquery as cq

    base = (cq.Workplane("XY", origin=(0, 1.27, 1.27)).rect(2.54, 2.54)
            .extrude(2.54).edges("|Z").chamfer(.34))
    post = (cq.Workplane("XY", origin=(0, 1.27, 3.81)).rect(.64, .64)
            .extrude(5.84).edges(">Z").chamfer(.19).edges("|Z").fillet(.025))
    tail = (cq.Workplane("YZ", origin=(-.32, 1.27, 0)).moveTo(-.32, 1.27)
            .lineTo(-.32, .83).threePointArc((-.077, .243), (.51, 0))
            .lineTo(2.58, 0).lineTo(2.58, .64).lineTo(.51, .64)
            .threePointArc((.376, .696), (.32, .83)).lineTo(.32, 1.27)
            .close().extrude(.64))
    for role, item in (("coating", base), ("post", post), ("termination", tail)):
        for row in (item, item.mirror("XZ")):
            for column in range(20):
                yield role, row.val().translate(((column-9.5)*2.54, 0, 0))
