"""Sunlord MPL2520S100MWT. 2011 MPL Series pp. 1 and 3. Millimetres."""
PART = "electronic_inductor_1008_10_micro_henry_sunlord_mpl2520s100mwt"
PACKAGE = "mpl2520_w"
BOUNDS = [2.5, 2.0, 1.1]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.041, .039, .047], .41),
    "termination": ("metal", [.69, .70, .71], .29),
}


def solids():
    import cadquery as cq
    # Rounded ferrite with folded end caps. Metallisation thickness is illustrative.
    core = cq.Workplane("XY").box(2.43, 1.93, 1.03).edges().fillet(.095).translate((0, 0, .55))
    yield "ceramic", core.val()
    for side in (-1, 1):
        cap = (cq.Workplane("XY").box(.5, 2.0, 1.1).edges("|X").fillet(.12)
               .edges(">X" if side > 0 else "<X").fillet(.052).translate((side, 0, .55)))
        yield "termination", cap.cut(core).val()
