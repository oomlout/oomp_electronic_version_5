"""Molex 713080000-SD A13 sheets 1, 2 and 8. Board surface is Z=0."""
PART = "electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_6_pin_with_posts_molex_71308_6106"
PACKAGE = "molex_71308_short_peg"
BOUNDS = [7.62, 7.0, 11.06]
PAGE = 8
MATERIALS = {"coating": ("plastic", [.016, .017, .020], .42),
             "termination": ("metal", [.71, .69, .65], .26)}


def solids():
    import cadquery as cq
    for x in (-2.54, 0, 2.54):
        for side in (-1, 1):
            y = 1.27 * side
            block = (cq.Workplane("XY", origin=(x, y, 1.26))
                     .box(2.54, 2.54, 2.30, centered=(True, True, False))
                     .edges("|Z").chamfer(.42).edges(">Z").fillet(.045))
            yield "coating", block.faces(">Z").workplane().rect(.64, .64).cutThruAll().val()
            post = (cq.Workplane("XY", origin=(x, y, 1.26))
                    .box(.64, .64, 8.40, centered=(True, True, False))
                    .edges(">Z").chamfer(.24).edges("|Z").fillet(.026))
            yield "termination", post.val()
            lead = [(side*a, z) for a, z in [
                (.95, 1.26), (.95, .78), (1.73, 0), (3.32, 0), (3.50, .18),
                (3.50, .46), (3.32, .64), (1.98, .64), (1.59, 1.03), (1.59, 1.26)]]
            yield "termination", (cq.Workplane("YZ", origin=(x-.32, 0, 0))
                                  .polyline(lead).close().extrude(.64)
                                  .edges("|X").fillet(.08).val())
    for x in (-1.27, 1.27):
        peg = (cq.Workplane("XY", origin=(x, 0, -1.40))
               .circle(.73).extrude(2.70).edges("<Z").chamfer(.31))
        yield "coating", peg.val()
