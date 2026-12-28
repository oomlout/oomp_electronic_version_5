"""Bourns MF-MSMF Rev AO, style 2 castellations and underside metallization."""
PART = "electronic_fuse_1812_resettable_2_5_amp_16_volt_bourns_mf_msmf250_16x_2"
PACKAGE = "bourns_msmf250"
BOUNDS = [4.60, 3.24, 1.15]
PAGE = 4
MARKING = dict(policy="verified_literal", text="C", maximum_width_mm=.62,
               maximum_height_mm=.66, physical_aspect=True)
INK = ("plastic", [.78, .65, .47], .46)
MATERIALS = {
    "coating": ("plastic", [.028, .024, .034], .44),
    "termination": ("metal", [.86, .62, .28], .33),
    "laminate": ("plastic", [.13, .083, .06], .47),
}


def solids():
    import cadquery as cq

    def box(x, z, w, h):
        return cq.Workplane("XY", origin=(x, 0, z)).box(w, 3.24, h, centered=(True, True, False))

    def bore(x, r):
        return cq.Workplane("XY", origin=(x, 0, -.01)).circle(r).extrude(1.20)

    stack = box(0, .025, 4.60, 1.11).edges("|Z").fillet(.04)
    for sign in (-1, 1):
        x = 2.30*sign
        stack = stack.cut(bore(x, .384))
        clip = box(0, 0, 4.60, 1.15)
        rim = bore(x, .384).intersect(clip).cut(bore(x, .355))
        foot = box(2.*sign, 0, .60, .025).cut(bore(x, .384))
        ring = cq.Workplane("XY", origin=(x, 0, 1.135)).circle(.515).extrude(.015)
        yield "termination", ring.intersect(clip).cut(bore(x, .384)).val()
        yield "termination", rim.val()
        yield "termination", foot.val()
    for z in (.26, .53, .8):
        seam = box(0, z, 2.38, .036)
        stack = stack.cut(seam)
        yield "laminate", seam.val()
    yield "coating", stack.val()
