"""Adam Tech ADC-028-1-T/R-PA10T. Face toward -X. PCB seating plane Z=0."""
PART = "electronic_connector_dc_power_jack_surface_mount_right_angle_adam_tech_adc_028_1_t_r_pa10t"
PACKAGE = "adc_028_1_pa10t"
PAGE = 1
BOUNDS = [14.70, 12.5, 12.2]
STUDIO_TURN = True  # Entry at negative X.
MATERIALS = {
    "ceramic": ("plastic", [.013, .013, .015], .27),
    "termination": ("metal", [.79, .78, .75], .20),
    "centre": ("metal", [.65, .64, .61], .22),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x - 7.35, y, z)).box(w, d, h, centered=(True, True, False))

    def axial(x, r, length):
        return cq.Workplane("YZ", origin=(x - 7.35, 0, 6.5)).circle(r).extrude(length)

    body = box(6.55, 0, 0, 13.10, 9., 11.).edges("|X").fillet(.40)
    body = body.cut(axial(-.1, 3.20, 9.45)).cut(box(5.15, 0, 1.1, 8.6, 4.65, 3.0))
    yield "ceramic", body.val()
    yield "ceramic", box(13.49, 0, .18, .78, 8.30, 10.28).edges("|X").fillet(.22).val()
    yield "centre", axial(1.45, 1., 8.55).edges("<X").fillet(.90).val()
    yield "centre", axial(13.80, 1.28, .90).edges(">X").fillet(.23).val()
    for x, r in ((5., .70), (9.50, .80)):
        peg = cq.Workplane("XY", origin=(x - 7.35, 0, -1.2)).circle(r).extrude(1.20)
        yield "ceramic", peg.edges("<Z").chamfer(.33).val()
    for x in (5., 11.15):
        for side in (-1, 1):
            yield "termination", box(x, side * 5.36, 0, 1.5, 1.78, .23).edges("|Z").fillet(.12).val()
            yield "termination", box(x, side * 4.61, .16, 1.5, .28, 2.30).val()
            yield "termination", box(x, side * 4.49, 2.24, 1.5, .51, .23).val()
    spring = [(1.2, 1.3), (1.9, 2.75), (4.97, 4.15), (7.10, 2.85), (9.4, 3.18),
              (9.4, 3.), (7.10, 2.64), (4.97, 3.94), (2.05, 2.60), (1.4, 1.3)]
    yield "termination", (cq.Workplane("XZ", origin=(-7.35, 1.2, 0))
                          .polyline(spring).close().extrude(2.4).val())
