"""KYOCERA AVX four-element 0612 capacitor array, drawing p. 6."""
PART = "electronic_capacitor_array_4_x_0603_22_pico_farad_8_pin_kyocera_avx_w3a45a220kat2a"
PACKAGE = "w3a45a220kat2a"
BOUNDS = [3.2, 1.6, 1.35]
PAGE = 2
MATERIALS = {
    "ceramic": ("plastic", [.51, .31, .16], .46),
    "termination": ("metal", [.73, .72, .71], .32),
}


def solids():
    import cadquery as cq

    blank = cq.Workplane("XY", origin=(0, 0, .675))
    yield "ceramic", blank.box(3.20, 1.56, 1.31).edges().fillet(.045).val()
    for x in (-1.14, -.38, .38, 1.14):
        for sign in (-1, 1):
            cap = blank.transformed(offset=(x, sign*.71, 0)).box(.41, .18, 1.35)
            yield "termination", cap.edges("|X").fillet(.042).edges("not |X").fillet(.011).val()
