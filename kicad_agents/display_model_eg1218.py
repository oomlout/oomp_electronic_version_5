"""E-Switch P040040 Rev C. Left detent. Display only."""
PART = "electronic_switch_slide_spdt_through_hole_e_switch_eg1218"
PACKAGE = "eg1218"
BOUNDS = [11.60, 4., 12.1]
PAGE = 1
MATERIALS = {
    "housing": ("plastic", [.22, .087, .036], .5),
    "steel": ("metal", [.68, .67, .62], .31),
    "actuator": ("plastic", [.015, .016, .017], .41),
    "termination": ("metal", [.83, .82, .78], .28),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-2.5, 0., 2.5):
        yield "termination", box(x, 0, 0, .60, .50, 5.12).edges("|Y and <Z").fillet(.28).val()
    base = box(0, 0, 5.12, 11.1, 3.95, .57)
    for sign in (-1, 1):
        base = base.union(box(sign*4.6, 0, 4.7, 1.72, 3.95, .43))
    yield "housing", base.edges("|Z").fillet(.055).val()
    case = box(0, 0, 5.69, 11.60, 4., 4.41).edges("|Z").fillet(.105).edges(">Z").fillet(.12)
    case = case.cut(box(0, 0, 9.74, 4.62, 2.10, .5))
    for sign in (-1, 1):
        case = case.union(box(sign*5.675, 0, 5.08, .25, 3.54, .68))
    yield "steel", case.val()
    lever = box(-1.25, 0, 9.75, 2., 2., 2.35).edges("|Z").fillet(.06).edges(">Z").fillet(.05)
    yield "actuator", lever.union(box(0, 0, 9.74, 4.61, 2.09, .12)).val()
