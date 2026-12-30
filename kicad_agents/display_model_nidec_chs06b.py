"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_switch_dip_switch_surface_mount_spst_6_position_recessed_actuator_nidec_components_chs_06b"
PACKAGE = "nidec_chs06b"
BOUNDS = [9.2, 8.0, 2.5]
PAGE = 8
MATERIALS = {
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.94, 0.61, 0.185], 0.245),
    'ceramic': ('plastic', [0.94, 0.38, 0.018], 0.38),
    'ink': ('plastic', [0.85, 0.48, 0.12], 0.41),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    body = box(0,0,.11,9.2,5.4,2.38).edges("|Z").fillet(.16)
    for i in range(6):
        x = (i - 2.5)*1.27
        body = body.cut(box(x,0,1.55,.86,2.66,1.1).edges("|Z").fillet(.07))
        yield "ceramic", box(x,-.58,1.56,.76,1.02,.84).edges("|Z").fillet(.11).val()
        for side in (-1, 1):
            yield "termination", box(x,side*3.605,0,.4,.79,.15).val()
            yield "termination", box(x,side*3.28,.15,.4,.15,.91).val()
            yield "termination", box(x,side*2.97,1.06,.4,.65,.15).val()
        yield "ink", cq.Workplane("XY", origin=(x,-1.99,2.49)).text(str(i+1), .92, .01).val()
    for x, c in ((-3.54, "O"), (-2.77, "N")):
        yield "ink", cq.Workplane("XY", origin=(x,1.99,2.49)).text(c, .92, .01).val()
    yield "coating", body.val()
