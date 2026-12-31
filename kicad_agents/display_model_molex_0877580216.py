"""Molex 87758-0216. Header cut width is illustrative per note 6."""
PART = "electronic_connector_header_2_mm_pitch_through_hole_dual_row_2_pin_male_molex_0877580216"
PACKAGE = "molex_0877580216"
PAGE = 1
BOUNDS = [2., 4., 8.10]
MATERIALS = {"coating": ("plastic", [.026, .025, .023], .47),
             "contact": ("metal", [.77, .47, .12], .29),
             "termination": ("metal", [.71, .70, .69], .35)}


def solids():
    import cadquery as cq

    base = cq.Workplane("XY", origin=(0, 0, 2.60)).box(2., 4., 1.50, centered=(True, True, False))
    base = base.edges("|Z").chamfer(.13).edges(">Z").chamfer(.05)
    for y in (-1, 1):
        opening = cq.Workplane("XY", origin=(0, y, 2.5)).rect(.50, .50).extrude(1.7)
        base = base.cut(opening)
        lower = cq.Workplane("XY", origin=(0, y, 0)).rect(.50, .50).extrude(4.10)
        yield "termination", lower.edges("<Z").chamfer(.14).val()
        post = cq.Workplane("XY", origin=(0, y, 4.10)).rect(.50, .50).extrude(4.00)
        yield "contact", post.edges(">Z").chamfer(.14).val()
    yield "coating", base.val()
