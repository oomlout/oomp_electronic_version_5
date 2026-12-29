"""PRT-09015. Six contacts from 4UCON 11029 A0, PCB top Z=0."""
PART = "electronic_connector_header_2_54_mm_pitch_surface_mount_single_row_6_pin_male_right_angle_sparkfun_prt_09015"
PACKAGE = "prt_09015"
BOUNDS = [15.24, 13.20, 4.66]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.012, .012, .017], .43),
             "termination": ("metal", [.86, .61, .26], .24)}


def solids():
    import cadquery as cq

    for x in (-5.08, 5.08):
        post = cq.Workplane("XY", origin=(x, 0, -1.2)).circle(.675).extrude(1.2)
        yield "coating", post.edges("<Z").fillet(.19).val()
    for x in (-6.35, -3.81, -1.27, 1.27, 3.81, 6.35):
        body = cq.Workplane("XY").box(2.54, 2.5, 3.46).translate((x, 0, 1.73))
        yield "coating", body.edges("|Y").chamfer(.39).edges("|X").fillet(.042).val()
        # Lead section in the YZ plane, comprising the post, bend and SMT foot.
        lead = (cq.Workplane("YZ", origin=(x - .32, 0, 0)).moveTo(-7.25, 1.41)
                .lineTo(1.63, 1.41).threePointArc((1.78, 1.39), (1.90, 1.33))
                .lineTo(3.74, .13).threePointArc((3.98, .025), (4.15, 0))
                .lineTo(5.95, 0).lineTo(5.95, .64).lineTo(4.19, .64)
                .threePointArc((4.08, .65), (3.99, .69)).lineTo(2.17, 1.90)
                .threePointArc((1.91, 2.02), (1.65, 2.05))
                .lineTo(-7.25, 2.05).close().extrude(.64))
        yield "termination", lead.faces("<Y or >Y").edges().chamfer(.18).val()
