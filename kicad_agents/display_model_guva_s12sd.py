"""Genicom GUVA-S12SD, cathode towards positive Y. Window unfilled for display."""
PART = "electronic_sensor_ultraviolet_photodiode_surface_mount_genicom_guva_s12sd"
PACKAGE = "guva_s12sd"
BOUNDS = [2.8, 3.5, 1.9]
PAGE = 1
MATERIALS = {
    "coating": ("plastic", [.87, .84, .76], .39),
    "termination": ("metal", [.73, .71, .69], .27),
    "reflector": ("metal", [.52, .60, .73], .38),
    "die": ("plastic", [.15, .22, .31], .23),
    "bond": ("metal", [.92, .69, .35], .22),
}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = block(0, 0, .12, 2.8, 3.25, 1.78).edges("|Z").fillet(.055)
    bevel = (cq.Workplane("XY", origin=(0, 0, 1.37)).polyline(
        [(.6, 1.625), (1.4, .825), (1.6, .825), (1.6, 1.8), (.6, 1.8)]).close().extrude(.6))
    well = (cq.Workplane("XY", origin=(0, 0, 1.05)).circle(.88)
            .workplane(offset=.85).circle(1.2).loft())
    yield "coating", body.cut(bevel).cut(well).val()
    for sign in [-1, 1]:
        lead = block(0, sign*1.35, 0, 2.2, .8, .12)
        lead = lead.union(block(0, sign*1.6875, .12, 2.2, .125, .88))
        yield "termination", lead.val()
    yield "reflector", cq.Workplane("XY", origin=(0, 0, 1.05)).circle(.8).extrude(.013).val()
    yield "die", block(0, 0, 1.063, .276, .276, .044).val()
    wire = cq.Workplane("YZ").spline([(0, 1.103), (.24, 1.35), (.6, 1.06)])
    yield "bond", cq.Workplane("XY", origin=(0, 0, 1.103)).circle(.012).sweep(wire).val()
