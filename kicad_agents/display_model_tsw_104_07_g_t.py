"""Samtec TSW-104-07-G-T. DS Fig 1. PCB surface at z=0."""
PART = "electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_12_pin_male_samtec_tsw_104_07_g_t"
PACKAGE = "tsw_104_07_g_t"
PAGE = 2
BOUNDS = [10.16, 7.62, 10.92]
MATERIALS = {
    "ceramic": ("plastic", [.016, .015, .018], .39),
    "termination": ("metal", [.84, .54, .16], .24),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-3.81, -1.27, 1.27, 3.81):
        strip = box(x, 0, .48, 2.54, 7.62, 2.06)
        strip = strip.edges("|Z").chamfer(.15).edges("|Y").chamfer(.13)
        for y in (-2.54, 0, 2.54):
            strip = strip.cut(box(x, y, .40, .65, .65, 2.3))
            pin = box(x, y, -2.54, .64, .64, 10.92)
            yield "termination", pin.edges("#Z").chamfer(.20).edges("|Z").fillet(.018).val()
        for y in (-3.55, 3.55):
            strip = strip.union(box(x, y, 0, 1.62, .5, .48))
        yield "ceramic", strip.val()
