"""SCD41-D-R2 display model. Sensirion SCD4x Version 1.7 April 2025. SCD41 range p. 1, power and pin map pp. 4–5, package and land drawing p. 24, reflow and laser marking p. 26, order p. 27."""
PART = "electronic_ic_sensor_gas_carbon_dioxide_lga_20_ep_sensirion_scd41_d_r2"
PACKAGE = "sensirion_scd41"
BOUNDS = [10.1, 10.1, 6.3]
PAGE = 26
MATERIALS = {"coating": ("plastic", [.83, .82, .79], .62),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["pin_indicator"] = ("plastic", [.12, .115, .11], .40)
MATERIALS["substrate"] = ("plastic", [.045, .043, .039], .45)
MATERIALS["cap"] = ("metal", [.51, .41, .22], .34)
MATERIALS["laser"] = ("plastic", [.035, .028, .021], .49)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    # Figure 3. Top view is rendered with positive Y toward the notch.
    yield "substrate", box(0, 0, .035, 10.1, 10.1, .765, .045)
    yield "pin_indicator", disc(-4.48, 4.46, .799, .27, .003)
    for i in (-2, -1, 0, 1, 2):
        for sign in (-1, 1):
            yield "termination", box(sign*4.05, 1.25*i, 0, 1.5, .8, .064, .012)
            yield "termination", box(1.25*i, sign*4.05, 0, .8, 1.5, .064, .012)
    for x in (-1., 1.):
        for y in (-1., 1.):
            yield "termination", box(x, y, 0, 1.75, 1.75, .064, .014)
    flange = cq.Workplane("XY").box(8.5, 8.5, .18).edges("|Z").fillet(1.44)
    yield "cap", flange.translate((0, 0, .89)).val()
    case = cq.Workplane("XY").box(7.8, 7.8, 5.19).edges("|Z").fillet(1.28)
    yield "cap", case.edges(">Z").fillet(.44).translate((0, 0, 3.555)).val()
    film = (cq.Workplane("XY", origin=(0, 0, 6.13))
            .polyline([(-2.60, 1.05), (-1.05, 2.60), (2.60, 2.60),
                       (2.60, -2.60), (-2.60, -2.60)]).close().extrude(.17)
            .edges("|Z").fillet(.30))
    yield "coating", film.val()
    # Fixed product code only. Figure 6 serial matrix is deliberately absent.
    laser = cq.Workplane("XZ", origin=(0, -3.898, 4.79)).text(
        "SCD41", 1.08, .008, font="Arial", combine=False)
    for glyph in laser.solids().vals():
        yield "laser", glyph
