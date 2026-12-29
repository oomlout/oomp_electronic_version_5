"""4UCON 12313, 40 contacts with two 2.5 mm spacers."""
PART = "electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_40_pin_tall_female_4ucon_12313"
PACKAGE = "4ucon_12313"
BOUNDS = [51.3, 5., 16.5]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.016, .017, .02], .39),
             "termination": ("metal", [.86, .56, .19], .25)}


def solids():
    import cadquery as cq

    centres = [(2.54*(i-9.5), y) for i in range(20) for y in (-1.27, 1.27)]
    block = cq.Workplane("XY", origin=(0, 0, 9.25)).box(51.3, 5., 8.5).edges("|Z").fillet(.40)
    block = block.faces(">Z").workplane().pushPoints(centres).rect(1., 1.).cutBlind(-6.2)
    yield "coating", block.faces(">Z").edges().chamfer(.30).val()
    for h in (1.25, 3.75):
        spacer = cq.Workplane("XY", origin=(0, 0, h)).box(50.8, 5., 2.5)
        yield "coating", spacer.edges().chamfer(.10).val()
    for x, y in centres:
        tail = cq.Workplane("XY", origin=(x, y, -1.5)).box(.64, .60, 3.)
        yield "termination", tail.faces("<Z").edges().chamfer(.16).val()
        for sign in (-1, 1):
            spring = cq.Workplane("XY", origin=(x, y+sign*.41, 9.85)).box(.65, .16, 5.1)
            yield "termination", spring.edges("|X").fillet(.06).val()
