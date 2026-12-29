"""TI DRB0008A, outline 4218875/A, nominal plan and maximum height."""
PART = "electronic_ic_audio_mono_class_d_amplifier_vson_8_ep_3x3_texas_instruments_tpa2005d1drbr"
PACKAGE = "drb0008a"
PAGE = 36
BOUNDS = [3., 3., 1.]
MARKING = dict(policy="verified_literal", text="BIQ", rotation_degrees=270,
               maximum_width_mm=1.04, maximum_height_mm=.43, offset_x_mm=.63)
MATERIALS = {"coating": ("plastic", [.029, .026, .032], .52),
             "termination": ("metal", [.64, .63, .60], .30)}


def solids():
    import cadquery as cq

    def metal(x, y, w, h):
        return cq.Workplane("XY", origin=(x, y, .09)).box(w, h, .18)

    block = cq.Workplane("XY", origin=(0, 0, .025)).rect(3., 3.).extrude(.975)
    block = block.edges().fillet(.035).faces(">Z").workplane().center(-1., 1.).hole(.28, .055)
    pad = metal(0, 0, 1.50, 1.75)
    for s in (-1, 1):
        for x in (-.325, .325):
            pad = pad.union(metal(x, s*1.18, .23, .64))
        for y in (-.975, -.325, .325, .975):
            lead = metal(s*1.30, y, .40, .31)
            lead = lead.edges("|Z and " + ("<X" if s > 0 else ">X")).fillet(.15)
            block = block.cut(lead)
            yield "termination", lead.val()
    yield "termination", pad.val()
    yield "coating", block.cut(pad).val()