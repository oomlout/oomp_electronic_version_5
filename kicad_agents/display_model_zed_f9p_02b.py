"""u-blox 02B mechanical specification p.19, horizontal with pin one at lower left."""
PART = "electronic_module_gnss_rtk_u_blox_zed_f9p_02b"
PACKAGE = "zed_f9p_02b"
BOUNDS = [22., 17., 2.4]
PAGE = 21
MARKING = dict(policy="illustrative_literal", text="ZED-F9P-02B-00",
               maximum_width_mm=12.15, maximum_height_mm=1.28, physical_aspect=True,
               offset_x_mm=-1.75)
INK = ("plastic", [.014, .016, .020], .38)
MATERIALS = {
    "ceramic": ("plastic", [.022, .063, .049], .42),
    "coating": ("plastic", [.84, .84, .80], .55),
    "termination": ("metal", [.89, .55, .16], .25),
    "lens": ("metal", [.60, .58, .54], .30),
    "pin_indicator": ("plastic", [.012, .012, .015], .37),
}


def lands():
    """Bottom copper in display axes. All 48 inner grounds are pad 55 in KiCad."""
    for s in (1,-1):
        for i in range(14):
            yield (1 if s == 1 else 28)+i, s*(-7.15+1.10*i), -7.45*s, .80, 1.50
        for i in range(13):
            yield (15 if s == 1 else 42)+i, 9.95*s, s*(-6.60+1.10*i), 1.50, .80
    for i in range(8):
        for j in range(6):
            yield 55, -7.35+i*2.1, -5.25+j*2.1, 1.1, 1.1


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    for _,x,y,w,d in lands():
        yield "termination", box(x,y,0,w,d,.04).val()
    yield "ceramic", box(0,0,.04,22.,17.,.64).edges("|Z").fillet(.14).val()
    shield = box(0,0,.68,21.15,16.15,1.66).edges("|Z").fillet(.48).edges(">Z").fillet(.24)
    for s in (-1,1):
        for x in (-8.,-5.,-2.,2.,5.,8.):
            shield = shield.cut(box(x,8.08*s,.66,1.40,.36,.45))
    yield "lens", shield.val()
    yield "coating", box(0,0,2.34,19.40,14.60,.05).edges("|Z").fillet(.53).val()
    yield "pin_indicator", cq.Workplane("XY",origin=(-7.82,-5.52,2.39)).circle(.83).extrude(.01).val()
