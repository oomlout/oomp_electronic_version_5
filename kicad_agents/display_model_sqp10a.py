"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_resistor_10_watt_through_hole_1_ohm_yageo_sqp10ajb_1r0"
PACKAGE = "sqp10a"
BOUNDS = [56.68, 9.5, 13]
PAGE = 7
MARKING = {'policy': 'illustrative_literal', 'text': 'YAGEO\n10W   1R0   J', 'physical_aspect': True, 'maximum_width_mm': 28, 'maximum_height_mm': 6.6}
INK = ('plastic', [0.018, 0.019, 0.024], 0.39)
MATERIALS = {
    'coating': ('plastic', [0.92, 0.91, 0.9], 0.39),
    'fill': ('plastic', [0.86, 0.833, 0.749], 0.4),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    case = box(0, 0, 4, 48, 9.5, 9).edges("|Z").fillet(.38).edges(">Z").chamfer(.16)
    yield "coating", case.cut(box(0, 0, 3.9, 45.8, 7.3, .55)).val()
    yield "fill", box(0, 0, 4.12, 45.8, 7.3, .33).val()
    for s in (-1, 1):
        path = (cq.Workplane("XZ").moveTo(s*27.94, 0).lineTo(s*27.94, 7)
                .threePointArc((s*(26.44 + 1.5 / 2**.5), 7 + 1.5 / 2**.5), (s*26.44, 8.5))
                .lineTo(s*23.95, 8.5))
        yield "termination", cq.Workplane("XY", origin=(s*27.94, 0, 0)).circle(.4).sweep(path).val()
