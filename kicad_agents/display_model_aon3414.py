"""AON3414, AOS PO-00034 G non-exposed package and PD-02210 A legend."""
PART = "electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_n_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aon3414"
PACKAGE = "dfn3x3a_8l_nep_p"
BOUNDS = [2.9, 2.8, .80]
PAGE = 1
MARKING = dict(policy="verified_literal", text="3414", maximum_width_mm=1.08,
               maximum_height_mm=.28, physical_aspect=True, offset_x_mm=.36, offset_y_mm=.20)
MATERIALS = {
    "coating": ("plastic", [.023, .022, .028], .48),
    "termination": ("metal", [.72, .70, .67], .31),
    "pin_indicator": ("plastic", [.10, .09, .10], .46),
}


def solids():
    import cadquery as cq
    foot = cq.Workplane("XY", origin=(0, 0, .025)).rect(2.9, 2.30).extrude(.125)
    cap = cq.Workplane("XY", origin=(0, 0, .15)).rect(2.9, 2.30).extrude(.65, taper=10)
    cap = cap.edges(">Z").fillet(.075)
    body = foot.union(cap)
    for y in (-1.21, 1.21):
        for x in (-.975, -.325, .325, .975):
            pad = cq.Workplane("XY", origin=(x, y, 0)).rect(.30, .38).extrude(.15)
            yield "termination", pad.val()
            body = body.cut(pad)
    dot = cq.Workplane("XY", origin=(-.95, -.67, .79)).circle(.085).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
