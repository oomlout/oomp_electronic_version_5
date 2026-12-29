"""Bourns 3314J-1. Slot, J hooks and top-view numbering per p. 1."""
PART = "electronic_potentiometer_trimmer_4_mm_100000_ohm_bourns_3314j_1_104e"
PACKAGE = "bourns_3314j_1"
PAGE = 6
BOUNDS = [4.5, 5., 2.55]
MARKING = dict(policy="verified_literal", text="104", physical_aspect=True,
               maximum_width_mm=1.13, maximum_height_mm=.44, offset_x_mm=-1.36, offset_y_mm=-1.84)
INK = ("plastic", [.04, .038, .036], .43)
MATERIALS = {
    "coating": ("metal", [.64, .61, .58], .44),
    "ceramic": ("plastic", [.69, .46, .25], .49),
    "rotor": ("plastic", [.84, .60, .25], .38),
    "termination": ("metal", [.73, .71, .68], .33),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    base = box(0,0,.20,4.28,4.5,2.14).edges("|Z").fillet(.13)
    recess = cq.Workplane("XY",origin=(0,0,1.87)).circle(1.30).extrude(.9)
    yield "ceramic", base.cut(recess).val()
    lid = box(0,0,2.34,4.50,4.50,.20).edges("|Z").fillet(.12).cut(recess)
    for side in (-1,1):
        lid = lid.union(box(2.195*side,0,.85,.11,1.74,1.49))
    yield "coating", lid.val()
    rotor = cq.Workplane("XY",origin=(0,0,1.87)).circle(1.23).extrude(.68).edges(">Z").fillet(.03)
    rotor = rotor.cut(box(0,0,2.04,.51,2.45,.57))
    for side in (-1,1):
        rotor = rotor.cut(cq.Workplane("XY",origin=(side*.58,.44,2.47)).circle(.19).extrude(.14))
    yield "rotor", rotor.val()
    for x,side,w in [(-1.175,-1,.8),(1.175,-1,.8),(0,1,1.3)]:
        hook = box(x,side*2.,0,w,1.,.20).union(box(x,side*2.4,.2,w,.2,.93))
        hook = hook.union(box(x,side*2.275,1.13,w,.45,.2))
        yield "termination", hook.edges("|X and <Z").fillet(.09).val()
    for angle in (90, 162, 342, 34):
        pointer = cq.Workplane("XY",origin=(0,0,2.54)).polyline([(1.38,-.22),(1.38,.22),(1.78,0)]).close()
        yield "pin_indicator", pointer.extrude(.004).rotate((0,0,0),(0,0,1),angle).val()
