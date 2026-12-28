"""MF-NSMF050-2. Bourns Style 1, pages 7–9. ENIG pads on both faces."""
PART = "electronic_fuse_1206_resettable_0_5_amp_13_2_volt_bourns_mf_nsmf050_2"
PACKAGE = "bourns_nsmf050"
BOUNDS = [3.2, 1.6, .66]
PAGE = 7
MARKING = dict(policy="verified_literal", text="4", underline=True,
               maximum_width_mm=.39, maximum_height_mm=.50, physical_aspect=True)
INK = ("plastic", [.77, .72, .61], .41)
MATERIALS = {
    "coating": ("plastic", [.028, .024, .032], .44),
    "termination": ("metal", [.86, .62, .28], .33),
    "laminate": ("plastic", [.115, .077, .06], .47),
}


def solids():
    import cadquery as cq

    def box(x, z, w, h):
        return cq.Workplane("XY", origin=(x, 0, z)).box(w, 1.60, h, centered=(True, True, False))

    def bore(x, r):
        return cq.Workplane("XY", origin=(x, 0, -.01)).circle(r).extrude(.68)

    stack = box(0, .018, 3.20, .624).edges("|Z").fillet(.03)
    for sign in (-1, 1):
        x = 1.6*sign
        stack = stack.cut(bore(x, .218))
        rim = bore(x, .218).intersect(box(0, 0, 3.2, .66)).cut(bore(x, .19))
        yield "termination", rim.val()
        for z in (0, .642):
            yield "termination", box(1.325*sign, z, .55, .018).cut(bore(x, .218)).val()
    seam = box(0, .317, 3.20, .026).cut(bore(-1.6, .218)).cut(bore(1.6, .218))
    yield "laminate", seam.val()
    yield "coating", stack.cut(seam).val()
