"""Murata BLM15PD300SN1D, nominal drawing dimensions. Display only."""
PART = "electronic_ferrite_bead_0402_30_ohm_murata_blm15pd300sn1d"
PACKAGE = "blm15pd300sn1d"
BOUNDS = [1., .5, .5]
PAGE = 4
MATERIALS = {
    "ceramic": ("plastic", [.025, .023, .025], .46),
    "termination": ("metal", [.74, .72, .70], .34),
}


def solids():
    import cadquery as cq

    blank = cq.Workplane("XY", origin=(0, 0, .25))
    yield "ceramic", blank.box(.50, .486, .486).edges("|X").fillet(.034).val()
    for sign in (-1, 1):
        cap = blank.transformed(offset=(sign*.375, 0, 0)).box(.25, .50, .50)
        yield "termination", cap.edges("|X").fillet(.039).edges("not |X").fillet(.009).val()
