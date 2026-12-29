"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_inductor_8_mm_x_8_mm_6_8_micro_henry_ze_zenr8040t6r8m_6_8uh"
PACKAGE = "zenr8040t6r8m"
BOUNDS = [8, 8, 4.2]
PAGE = 3
MARKING = {'policy': 'verified_literal', 'text': '6R8', 'physical_aspect': True, 'maximum_width_mm': 4.61, 'maximum_height_mm': 2.9}
INK = ('plastic', [0.018, 0.019, 0.024], 0.39)
MATERIALS = {
    'coating': ('plastic', [0.148, 0.141, 0.158], 0.58),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'resin': ('plastic', [0.041, 0.038, 0.049], 0.49),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    for x in (-3, 3):
        yield "termination", box(x, 0, 0, 2, 6.3, .18).edges("|Z").fillet(.11).val()
    for z, h in ((.18, .89), (3.38, .82)):
        plate = box(0, 0, z, 8, 8, h).edges("|Z").chamfer(.61)
        for x in (-3.62, 3.62):
            for y in (-3.63, 3.63):
                plate = plate.cut(disc(x, y, z-.1, .56, h+.2))
        yield "coating", plate.edges("not |Z").fillet(.04).val()
    yield "resin", disc(0, 0, 1.07, 3.86, 2.31).edges().fillet(.29).val()
