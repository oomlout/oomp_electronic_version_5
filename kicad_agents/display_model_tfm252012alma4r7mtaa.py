"""TDK TFM252012ALMA4R7MTAA, p. 3 at maximum height. Display only."""
PART = "electronic_inductor_1008_4_7_micro_henry_tdk_tfm252012alma4r7mtaa"
PACKAGE = "tfm252012alma"
BOUNDS = [2.5, 2., 1.2]
PAGE = 3
MATERIALS = {
    "ceramic": ("plastic", [.025, .023, .025], .46),
    "termination": ("metal", [.74, .72, .70], .34),
}


def solids():
    import cadquery as cq

    blank = cq.Workplane("XY", origin=(0, 0, .6))
    yield "ceramic", blank.box(1.32, 1.97, 1.17).edges("|X").fillet(.034).val()
    for sign in (-1, 1):
        cap = blank.transformed(offset=(sign*.95, 0, 0)).box(.60, 2., 1.20)
        yield "termination", cap.edges("|X").fillet(.039).edges("not |X").fillet(.009).val()
