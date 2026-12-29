"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_inductor_5_mm_x_5_mm_8_2_micro_henry_ze_zenr5040t8r2m_8_2uh"
PACKAGE = "zenr5040t8r2m"
BOUNDS = [5, 5, 4]
PAGE = 3
MARKING = {'policy': 'verified_literal', 'text': '8R2', 'physical_aspect': True, 'maximum_width_mm': 2.77, 'maximum_height_mm': 1.55}
INK = ('plastic', [0.018, 0.019, 0.024], 0.39)
MATERIALS = {
    'coating': ('plastic', [0.123, 0.116, 0.143], 0.58),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'resin': ('plastic', [0.041, 0.038, 0.049], 0.49),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    for x in (-1.875, 1.875):
        yield "termination", box(x, 0, 0, 1.25, 4, .18).edges("|Z").fillet(.08).val()
    for z, h in ((.18, .82), (3.27, .73)):
        plate = box(0, 0, z, 5, 5, h).edges("|Z").fillet(.19)
        for x in (-1.91, 1.91):
            for y in (-2.66, 2.66):
                plate = plate.cut(disc(x, y, z-.1, .4, h+.2))
        yield "coating", plate.edges("not |Z").chamfer(.04).val()
    yield "resin", disc(0, 0, 1, 2.36, 2.27).edges().chamfer(.17).val()
