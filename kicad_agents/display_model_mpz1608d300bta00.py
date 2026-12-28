"""TDK MPZ1608D300BTA00, nominal drawing dimensions. Display only."""
PART = "electronic_ferrite_bead_0603_30_ohm_tdk_mpz1608d300bta00"
PACKAGE = "mpz1608d300bta00"
BOUNDS = [1.6, .8, .8]
PAGE = 6
MATERIALS = {
    "ceramic": ("plastic", [.025, .023, .025], .46),
    "termination": ("metal", [.74, .72, .70], .34),
}


def solids():
    import cadquery as cq

    blank = cq.Workplane("XY", origin=(0, 0, .4))
    yield "ceramic", blank.box(1.04, .78, .78).edges("|X").fillet(.034).val()
    for sign in (-1, 1):
        cap = blank.transformed(offset=(sign*.65, 0, 0)).box(.30, .80, .80)
        yield "termination", cap.edges("|X").fillet(.039).edges("not |X").fillet(.009).val()
