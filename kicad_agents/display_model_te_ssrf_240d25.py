"""SSRF-240D25 viewed from the fins, pins 4 to 1 from left to right."""
PART = "electronic_relay_solid_state_spst_no_zero_cross_3_to_15_volt_through_hole_te_connectivity_ssrf_240d25"
PACKAGE = "ssrf_240d25"
PAGE = 1
BOUNDS = [43.1, 22.8, 41.9]
MATERIALS = {"coating": ("plastic", [.018, .019, .024], .29),
             "termination": ("metal", [.64, .62, .59], .32),
             "legend": ("plastic", [.62, .63, .65], .51)}


def solids():
    import cadquery as cq

    def casing(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h / 2)).val())

    yield "coating", casing(0, 6.95, 7.6, 43.1, 5.1, 24., 1.55)
    yield "coating", casing(-6.2, 10.25, 18, 11, 2.3, 9, 1.)
    yield "coating", casing(0, 2.65, 10., 38.1, 3.5, 31.9, .85)
    for x in (-18.05, -10.7, 10.7, 18.05):
        yield "coating", casing(x, -5.25, 10., 2., 12.3, 31.9, .94)
    for x in (-13.97, -8.89, 3.81, 13.97):
        yield "termination", cq.Workplane("XY", origin=(x, 6.9, 0)).circle(.5).extrude(7.6).val()
    face = cq.Workplane("XZ", origin=(0, .903, 23))
    text = face.text("SSRF-240D25", 2.47, .012, font="Arial", combine=False)
    for glyph in text.val().Solids():
        yield "legend", glyph
