"""Murata CSTCR4M00G53-R0, product sheet p. 1, C22122 frequency digits."""
PART = "electronic_crystal_4520_surface_mount_3_pin_ceramic_resonator_4_mhz_15_pf_murata_electronics_cstcr4m00g53_r0"
PACKAGE = "cstcr4m00g53_r0"
PAGE = 1
BOUNDS = [4.5, 2., 1.15]
MARKING = dict(policy="verified_literal", text="400", maximum_width_mm=1.13,
               maximum_height_mm=.48, physical_aspect=True, offset_x_mm=-1.01)
INK = ("plastic", [.87, .86, .79], .42)
MATERIALS = {"coating": ("metal", [.61, .53, .49], .38),
             "ceramic": ("plastic", [.77, .75, .71], .38),
             "termination": ("metal", [.90, .63, .28], .29)}


def solids():
    import cadquery as cq

    def slab(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    base = slab(0, 0, .02, 4.5, 2, .36).edges("|Z").fillet(.055)
    for x in (-1.5, 0., 1.5):
        strip = slab(x, 0, 0, .4, 1.98, .02)
        for side in (-1, 1):
            y = side*.875
            slot = cq.Workplane("XY", origin=(x, side, -.01)).circle(.103).extrude(.43)
            ring = cq.Workplane("XY", origin=(x, side, 0)).circle(.128).extrude(.4)
            base = base.cut(ring.intersect(slab(x, y, 0, .8, .25, .4)))
            end = slab(x, y, 0, .8, .25, .02).union(slab(x, y, .38, .8, .25, .02))
            end = end.union(ring.intersect(slab(x, y, 0, .8, .25, .4))).cut(slot)
            strip = strip.cut(slot).union(end)
        yield "termination", strip.val()
    yield "ceramic", base.val()
    yield "coating", slab(0, 0, .38, 4.08, 1.4, .77).edges("|Z").fillet(.17).edges(">Z").fillet(.12).val()
