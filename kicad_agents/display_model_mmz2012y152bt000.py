"""TDK mmz2012y152bt000 nominal chip bead with silver end caps."""
PART = "electronic_ferrite_bead_0805_1500_ohm_tdk_mmz2012y152bt000"
PACKAGE = "mmz2012y152bt000"
BOUNDS = [2., 1.25, 0.85]
PAGE = 6
MATERIALS = {
    "ceramic": ("plastic", [.025, .023, .025], .46),
    "termination": ("metal", [.74, .72, .70], .34),
}


def solids():
    import cadquery as cq

    w, d, h = BOUNDS
    blank = cq.Workplane("XY", origin=(0, 0, h/2))
    yield "ceramic", blank.box(1.16, d-.043, h-.043).edges("|X").fillet(.058).val()
    for sign in (-1, 1):
        cap = blank.transformed(offset=(sign*.75, 0, 0)).box(.50, d, h)
        yield "termination", cap.edges("|X").fillet(.074).edges("not |X").fillet(.014).val()
