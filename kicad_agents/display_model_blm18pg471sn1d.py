"""Murata BLM18PG471SN1D, nominal drawing dimensions. Display only."""
PART = "electronic_ferrite_bead_0603_470_ohm_murata_blm18pg471sn1d"
PACKAGE = "blm18pg471sn1d"
BOUNDS = [1.6, .8, .8]
PAGE = 5
MATERIALS = {
    "ceramic": ("plastic", [.025, .023, .025], .46),
    "termination": ("metal", [.74, .72, .70], .34),
}


def solids():
    import cadquery as cq

    blank = cq.Workplane("XY", origin=(0, 0, .4))
    yield "ceramic", blank.box(.84, .78, .78).edges("|X").fillet(.034).val()
    for sign in (-1, 1):
        cap = blank.transformed(offset=(sign*.6, 0, 0)).box(.40, .80, .80)
        yield "termination", cap.edges("|X").fillet(.039).edges("not |X").fillet(.009).val()
