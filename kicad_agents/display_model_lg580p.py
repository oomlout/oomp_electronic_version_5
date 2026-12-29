"""Quectel LG580P (03), figures 19–21. Pin 1 top left."""
PART = "electronic_module_gnss_rtk_quectel_lg580p03aamd_sh"
PACKAGE = "lg580p"
BOUNDS = [16., 21., 2.7]
PAGE = 51
MARKING = dict(policy="verified_literal", text="LG580P", physical_aspect=True,
               maximum_width_mm=6.15, maximum_height_mm=1.46,
               offset_x_mm=-3.45, offset_y_mm=4.86)
INK = ("metal", [.28, .25, .21], .50)
MATERIALS = {
    "pcb": ("plastic", [.014, .053, .057], .38),
    "coating": ("metal", [.68, .67, .63], .42),
    "termination": ("metal", [.85, .57, .17], .28),
    "pin_indicator": INK,
}


def lands():
    for side in (-1,1):
        for i in range(13):
            yield (1 if side == -1 else 25)+i, 6.95*side, round((i-6)*1.27*side,2), 1.5, .8
        for i in range(11):
            yield (14 if side == -1 else 38)+i, round((5-i)*1.27*side,2), 9.45*side, .8, 1.5
    for i in range(-2,3):
        for j in range(-3,4):
            yield 49, round(i*2.1,2), round(j*2.1,2), 1., 1.


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    for _, x, y, w, h in lands():
        if (x,y) == (-4.2,6.3):
            yield "termination", cq.Workplane("XY", origin=(x,y,0)).circle(.5).extrude(.035).val()
        else:
            yield "termination", box(x,y,0,w,h,.035).val()
    yield "pcb", box(0,0,.035,16,21,.965).val()
    cap = box(0,0,1,15.1,20.,1.697).edges("|Z").fillet(.30).edges(">Z").fillet(.17)
    yield "coating", cap.val()
    yield "pin_indicator", cq.Workplane("XY",origin=(-6.55,8.98,2.697)).circle(.38).extrude(.003).val()
