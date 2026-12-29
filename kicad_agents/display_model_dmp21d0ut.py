"""DS35297 p. 6 SOT523. Top view, G at lower left and S at lower right."""
PART = "electronic_transistor_sot_523_mosfet_p_channel_enhancement_mode_20_volt_diodes_incorporated_dmp21d0ut_7"
PACKAGE = "dmp21d0ut"
PAGE = 1
BOUNDS = [1.6, 1.6, .75]
MARKING = dict(policy="verified_literal", text="PBC", physical_aspect=True,
               maximum_width_mm=.61, maximum_height_mm=.25, offset_x_mm=-.32)
MATERIALS = {
    "coating": ("plastic", [.022, .022, .025], .49),
    "termination": ("metal", [.64, .63, .61], .29),
}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY", origin=(0, 0, .40)).box(1.6, .8, .70)
    yield "coating", body.edges().chamfer(.045).val()
    # 0.22 wide formed strip, 0.12 thick and 0.22 foot.
    for x, side in [(-.5, -1), (.5, -1), (0., 1)]:
        yz = [(side*y, z) for y, z in [
            (.36, .34), (.44, .34), (.55, 0.), (.80, 0.), (.80, .12),
            (.64, .12), (.53, .46), (.36, .46)]]
        lead = cq.Workplane("YZ", origin=(x-.11, 0, 0)).polyline(yz).close().extrude(.22)
        yield "termination", lead.edges("|X").fillet(.025).val()
