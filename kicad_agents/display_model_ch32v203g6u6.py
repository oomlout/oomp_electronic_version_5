"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_ic_microcontroller_risc_v_32_bit_qfn_28_ep_4x4_wch_ch32v203g6u6"
PACKAGE = "ch32v203g6u6"
BOUNDS = [4, 4, 0.75]
PAGE = 60
MARKING = {'policy': 'verified_literal', 'text': 'CH32V203\nG6U6', 'rotation_degrees': 270, 'maximum_width_mm': 2.85, 'maximum_height_mm': 0.98, 'offset_x_mm': 0.68}
INK = ('plastic', [0.35, 0.31, 0.24], 0.46)
MATERIALS = {
    'coating': ('plastic', [0.018, 0.016, 0.018], 0.44),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'pin_indicator': ('plastic', [0.35, 0.31, 0.24], 0.46),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    body = box(0, 0, .025, 4, 4, 0.725).edges("|Z").fillet(.035).edges(">Z").fillet(.028)
    for sign in (-1, 1):
        v = sign * 1.825
        for i in range(7):
            u = (i - 3.0) * 0.4
            for x, y, w, d in ((v, u, 0.35, 0.2), (u, v, 0.2, 0.35)):
                pad = box(x, y, 0, w, d, .15).edges("|Z").fillet(.024)
                body = body.cut(pad)
                yield "termination", pad.val()
    yield "termination", box(0, 0, 0, 2.7, 2.7, .025).edges("|Z and <X and >Y").chamfer(.25).val()
    dot = disc(-1.6, 1.6, 0.74, .115, .01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
