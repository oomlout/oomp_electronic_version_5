"""Sumida CR54 nominal dimensions, open ferrite drum and 470 value stamp."""
PART = "electronic_inductor_cr54_surface_mount_47_micro_henry_sumida_cr54np_470lc"
PACKAGE = "sumida_cr54np_470lc"
BOUNDS = [5.3, 5.8, 4.5]
PAGE = 2
MARKING = dict(policy="verified_literal", text="470", maximum_width_mm=2.78,
               maximum_height_mm=1.27, physical_aspect=True)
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
        disc = cq.Workplane("XY", origin=(0, 0, z)).circle(2.64).extrude(.54)
        disc = disc.intersect(box(0, 0, z, 4.84, 5.4, .54))
        for s in (-1, 1):
            disc = disc.cut(cq.Workplane("XY", origin=(0, s*2.54, z)).circle(.36).extrude(.54))
        return disc.edges("|Z").fillet(.075).edges(">Z").fillet(.04)

    yield "coating", flange(3.96).val()
    yield "ceramic", flange(1.02).val()
    yield "ceramic", cq.Workplane("XY", origin=(0, 0, 1.56)).circle(1.80).extrude(2.4).val()
    # Illustrative outer winding courses. The electrical turn count is unspecified.
    yield "lens", cq.Workplane("XY", origin=(0, 0, 1.56)).circle(2.062).circle(1.8).extrude(2.4).val()
    for i in range(12):
        yield "lens", cq.Solid.makeTorus(2.16, .098, (0, 0, 1.66+i*.2))
    yield "ceramic", box(0, 0, .18, 5.30, 5.46, .84).edges("|Z").fillet(.25).val()
    for sign in (-1, 1):
        base = box(0, 2.075*sign, 0, 4.70, 1.65, .18)
        edge = box(0, 2.815*sign, .18, 4.70, .17, .77)
        yield "termination", base.union(edge).edges("|Z").fillet(.04).val()
