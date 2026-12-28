"""AOS PO-00047 rev I. Same outline as display_model_aos_dfn3x3a, mark PD-02823."""
PART = "electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_p_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aonr21307"
PACKAGE = "aonr21307"
BOUNDS = [3.20, 3.20, .80]
PAGE = 1
MARKING = dict(policy="verified_literal", text="21307", maximum_width_mm=1.30,
               maximum_height_mm=.29, physical_aspect=True, offset_x_mm=.31)
INK = ("plastic", [.43, .41, .35], .44)
MATERIALS = {
    "coating": ("plastic", [.018, .019, .022], .46),
    "termination": ("metal", [.69, .67, .59], .32),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = block(0, 0, .025, 3., 3., .775).edges("|Z").fillet(.11).edges(">Z").fillet(.08)
    drain = block(0, .225, 0, 2.35, 1.75, .15)
    for x in (-.975, -.325, .325, .975):
        lead = block(x, -1.4, 0, .30, .40, .15)
        yield "termination", lead.val()
        body = body.cut(lead)
        drain = drain.union(block(x, 1.325, 0, .30, .55, .15))
    for x in (-1.35, 1.35):
        drain = drain.union(block(x, 0, 0, .50, .33, .15))
    yield "termination", drain.val()
    index = cq.Workplane("XY", origin=(-1.13, -1.13, .795)).circle(.082).extrude(.005)
    yield "coating", body.cut(drain).cut(index).val()
    yield "pin_indicator", index.val()
