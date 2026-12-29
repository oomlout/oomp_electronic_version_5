"""Sumida CR75 pp. 1–2, terminal axis along X for KiCad."""
PART = "electronic_inductor_cr75_surface_mount_68_micro_henry_sumida_cr75np_680kc"
PACKAGE = "sumida_cr75np_680kc"
BOUNDS = [7.8, 7., 5.]
PAGE = 2
MARKING = dict(policy="verified_literal", text="680K", maximum_width_mm=4.3,
               maximum_height_mm=1.4, physical_aspect=True)
INK = ("plastic", [.73, .72, .65], .46)
MATERIALS = {
    "ceramic": ("plastic", [.021, .021, .024], .38),
    "coating": ("plastic", [.037, .035, .034], .53),
    "termination": ("metal", [.72, .72, .68], .27),
    "lens": ("metal", [.54, .17, .052], .27),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def flange(z):
        disc = cq.Workplane("XY", origin=(0, 0, z)).circle(3.58).extrude(.62)
        disc = disc.intersect(box(0, 0, z, 7.3, 6.68, .62))
        for s in (-1, 1):
            disc = disc.cut(cq.Workplane("XY", origin=(s*3.49, 0, z)).circle(.49).extrude(.62))
        return disc.edges("|Z").fillet(.08).edges(">Z").fillet(.05)

    yield "coating", flange(4.38).val()
    yield "ceramic", flange(1.12).val()
    yield "ceramic", cq.Workplane("XY", origin=(0, 0, 1.74)).circle(2.21).extrude(2.64).val()
    # Visible winding courses only. Turn count is illustrative.
    yield "lens", cq.Workplane("XY", origin=(0, 0, 1.74)).circle(2.61).circle(2.21).extrude(2.64).val()
    for i in range(11):
        yield "lens", cq.Solid.makeTorus(2.725, .115, (0, 0, 1.86+i*.24))
    yield "ceramic", box(0, 0, .2, 7.42, 7., .92).edges("|Z").fillet(.32).val()
    for sign in (-1, 1):
        base = box(3.025*sign, 0, 0, 1.75, 4.70, .20)
        edge = box(3.805*sign, 0, .20, .19, 4.70, .84)
        yield "termination", base.union(edge).edges("|Z").fillet(.04).val()
