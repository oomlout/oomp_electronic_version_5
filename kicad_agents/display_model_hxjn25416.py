"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_16_pin_shrouded_hanxia_hx_jn2_54_2x8p_zz_h8_9"
PACKAGE = "hxjn25416"
BOUNDS = [8.9, 27.92, 12.1]
PAGE = 1
MATERIALS = {
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.84, 0.68, 0.37], 0.29),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    shell = box(0, 0, 3.2, 8.9, 27.92, 8.9).edges("|Z").fillet(.11)
    cavity = box(0, 0, 5.6, 6.5, 25.6, 7.4)
    shell = shell.cut(cavity).faces(">Z").edges().chamfer(.075)
    shell = shell.cut(box(-4, 0, 5.2, 2.5, 4.5, 8))
    for s in (-1, 1):
        shell = shell.cut(box(0, s*13.5, 5.65, 3.2, 2, 4))
    marker = (cq.Workplane("YZ", origin=(-4.46, 8.89, 10))
              .polyline([(-.75,.9), (.75,.9), (0,-.9)]).close().extrude(.16))
    yield "coating", shell.cut(marker).val()
    for i in range(8):
        for x in (-1.27, 1.27):
            pin = box(x, 8.89-2.54*i, 0, .64, .64, 11.5)
            yield "termination", pin.edges("not |Z").chamfer(.16).val()
