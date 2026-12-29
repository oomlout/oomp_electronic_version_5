"""ams AS7265x Fig. 61 package and Fig. 67 device code."""
PART = "electronic_ic_sensor_spectral_visible_nir_6_channel_lga_20_ams_osram_as72652_blgt"
PACKAGE = "as72652_blgt"
BOUNDS = [4.7, 4.5, 2.5]
PAGE = 56
MARKING = dict(policy="verified_literal", text="AS7266", physical_aspect=True,
               maximum_width_mm=2.05, maximum_height_mm=.44, offset_y_mm=-.73)
INK = ("plastic", [.42, .43, .39], .48)
MATERIALS = {
    "coating": ("plastic", [.016, .018, .023], .42),
    "substrate": ("plastic", [.035, .033, .04], .47),
    "termination": ("metal", [.82, .62, .35], .34),
    "lens": ("metal", [.034, .068, .15], .13),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for i in range(5):
        u = (i-2)*.65
        for sign in (-1, 1):
            yield "termination", box(sign*2.025, u, 0, .45, .30, .03).val()
            yield "termination", box(u, sign*1.925, 0, .30, .45, .03).val()
    yield "substrate", box(0, 0, .03, 4.70, 4.50, .27).val()
    index = cq.Workplane("XY", origin=(0, 0, .025))
    yield "termination", index.polyline([(-2.18, 2.10), (-1.85, 2.10), (-2.18, 1.77)]).close().extrude(.005).val()
    body = box(0, 0, .30, 4.70, 4.50, 2.20).edges("|Z").fillet(.045).edges(">Z").fillet(.04)
    axis = cq.Workplane("XY", origin=(.01, .388, 2.2))
    yield "coating", body.cut(axis.circle(.375).extrude(.35)).val()
    yield "lens", axis.circle(.375).extrude(.06).val()
