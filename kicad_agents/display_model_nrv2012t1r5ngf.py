"""Taiyo Yuden NRV2012T1R5NGF with octagonal core and bottom contacts."""
PART = "electronic_inductor_2_mm_x_2_mm_1_5_micro_henry_taiyo_yuden_nrv2012t1r5ngf"
PACKAGE = "nrv2012t1r5ngf"
BOUNDS = [2., 2., 1.2]
PAGE = 3
MATERIALS = {
    "coating": ("plastic", [.12, .113, .114], .58),
    "ceramic": ("plastic", [.225, .218, .21], .52),
    "termination": ("metal", [.74, .72, .68], .30),
    "pin_indicator": ("metal", [.68, .28, .13], .42),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    base = box(0,0,.09,2.,2.,1.02).edges("|Z").chamfer(.38)
    yield "coating", base.edges(">Z").fillet(.04).val()
    top = box(0,0,1.11,1.97,1.97,.09).edges("|Z").chamfer(.55)
    yield "ceramic", top.edges(">Z").fillet(.027).val()
    for side in (-1, 1):
        yield "termination", box(side*.75,0,0,.5,1.25,.09).edges("|Z").fillet(.04).val()
        turn = cq.Workplane("YZ",origin=(side*.99,side*.37,.16)).circle(.042).extrude(side*.01)
        yield "pin_indicator", turn.val()
