"""Samtec FTSH-105-01-L-D. Display geometry in mm, z=0 at PCB top."""
PART = "electronic_connector_header_1_27_mm_pitch_through_hole_dual_row_10_pin_samtec_ftsh_105_01_l_d"
PACKAGE = "ftsh_105_01_l_d"
BOUNDS = [6.35, 3.43, 7.86]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.014, .015, .017], .28),
    "pin_indicator": ("metal", [.97, .68, .23], .22),
    "termination": ("metal", [.65, .67, .69], .31),
}


def solids():
    import cadquery as cq
    # Scalloped breakaway strip and end bevels are representative. Pin 1
    # starts the front row. All ten posts are populated, even for NC nets.
    outline = []
    for i in range(5):
        x = (i - 2) * 1.27
        outline.extend([(x - .635, 1.215), (x - .49, 1.715), (x + .49, 1.715)])
    outline += [(3.175, 1.215)]
    outline += [(x, -y) for x, y in reversed(outline)]
    positions = [(i * 1.27, y) for i in range(-2, 3) for y in (-.635, .635)]
    body = (cq.Workplane("XY").polyline(outline).close().extrude(2.51)
            .edges("|Z").fillet(.085).edges(">Z or <Z").chamfer(.032))
    body = body.cut(cq.Workplane("XY", origin=(0, 0, -.1)).pushPoints(positions)
                    .rect(.412, .412).extrude(2.75))
    yield "ceramic", body.val()
    post = (cq.Workplane("XY").rect(.406, .406).extrude(3.15)
            .edges(">Z").chamfer(.24, .108).val())
    tail = cq.Workplane("XY").rect(.406, .406).extrude(4.71).edges("<Z").chamfer(.022).val()
    for x, y in positions:
        yield "pin_indicator", post.translate((x, y, 2.41))
        yield "termination", tail.translate((x, y, -2.30))
