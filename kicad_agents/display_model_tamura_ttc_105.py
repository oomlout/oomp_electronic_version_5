"""Tamura TTC-105, P-A1-10015 rev G p. 1. Approximate display materials."""
PART = "electronic_transformer_signal_21_3_mm_x_16_mm_1_to_1_tamura_ttc_105"
PACKAGE = "tamura_ttc_105"
BOUNDS = [21.3, 16., 22.8]
PAGE = 1
MATERIALS = {"coating": ("metal", [.49, .46, .40], .36),
             "strap": ("metal", [.46, .43, .37], .32),
             "bobbin": ("plastic", [.54, .45, .29], .46),
             "tape": ("plastic", [.019, .014, .013], .39),
             "core": ("metal", [.13, .12, .115], .40),
             "pin_indicator": ("plastic", [.009, .008, .008], .44),
             "termination": ("metal", [.65, .64, .61], .31)}
MARKING = dict(policy="verified_literal", text="TAMURA\nTTC-105", offset_x_mm=-3.6,
               physical_aspect=True, maximum_width_mm=7.1, maximum_height_mm=4.2)
INK = ("plastic", [.009, .008, .008], .44)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        body = cq.Workplane("XY").box(w, d, h).translate((x, y, z + h/2))
        return body.edges().fillet(radius).val()

    yield "coating", box(0, 0, 22.3, 21.3, 6.3, .5, .155)
    for sign in (-1, 1):
        yield "strap", box(sign * 10.42, 0, 5.1, .46, 6.3, 17.4, .135)
        yield "strap", box(sign * 8.42, 0, 4.9, 4.42, 6.3, .44, .14)
    yield "core", box(0, 0, 5.37, 20.43, 5.87, 17., .19)
    for i in range(12):
        yield "core", box(0, (i-5.5)*.473, 5.39, 20.47, .47, 16.94, .035)
    for z in (5.42, 19.8):
        yield "bobbin", box(0, 0, z, 14.7, 16., 1.19, .32)
    for i in range(24):
        band = cq.Workplane("XY").box(13.75, 14.86, .555).translate((0, 0, 6.85+i*.55))
        yield "tape", band.edges("|Z").fillet(3.55).edges("not |Z").fillet(.047).val()
    for y in (-5.35, 5.35):
        yield "bobbin", box(0, y, 3.8, 13.7, 3.25, 1.89, .21)
        for x in (-4.75, 4.75):
            yield "termination", box(x, y, 0, 1.02, .41, 4.1, .058)
    yield "pin_indicator", cq.Workplane("XY", origin=(-5.25, -5.23, 20.989)).circle(.69).extrude(.015).val()
