"""S70KS1281DPBHV020 Nominal display model in millimetres."""
PART = "electronic_ic_memory_hyperram_fbga_24_cypress_semiconductor_s70ks1281dpbhv020"
PACKAGE = "s70ks1281dpbhv020"
BOUNDS = [6, 8, 1]
PAGE = 46
MARKING = dict(policy="verified_literal", text="7KS1281DPHV02", physical_aspect=True,
               maximum_width_mm=5.1, maximum_height_mm=.69,rotation_degrees=270)
INK = ("plastic", [.48, .47, .43], .44)
MATERIALS = {
    "substrate": ("plastic", [.035, .033, .029], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("plastic", [.021, .019, .025], .38),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w, d, h = BOUNDS
    base = 0.26
    r = 0.2
    yield "substrate", box(0, 0, base, w, d, .065).val()
    body = box(0, 0, base+.065, w, d, h-base-.065).edges("|Z").fillet(.022)
    index = cq.Workplane("XY", origin=(-w*.37, d*.37, h-.006)).circle(w*.042).extrude(.006)
    yield "coating", body.cut(index).val()
    yield "pin_indicator", index.val()
    ball = cq.Workplane("XY", origin=(0, 0, r)).sphere(r)
    cap = ball.intersect(box(0, 0, 0, r*3, r*3, base)).val()
    for x, y in [(x, y) for x in range(-2, 3) for y in range(-2, 3) if (x,y)!=(-2,2)]:
        yield "termination", cap.translate((x, y, 0))
