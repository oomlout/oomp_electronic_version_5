"""Simblee RFD77402. Display-only optical surfaces per Fig. 18."""
PART = "electronic_sensor_distance_time_of_flight_lga_12_rf_digital_rfd77402"
PACKAGE = "rfd77402"
PAGE = 33
BOUNDS = [4.8, 2.8, 1.]
MATERIALS = {"coating": ("plastic", [.026, .025, .029], .38),
             "substrate": ("plastic", [.046, .043, .04], .51),
             "lens": ("lens", [.07, .062, .081], .11),
             "pin_indicator": ("plastic", [.007, .007, .007], .45),
             "termination": ("metal", [.82, .48, .12], .33)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    shell = box(0, 0, .20, 4.8, 2.8, .80).edges("|Z").fillet(.035).edges(">Z").chamfer(.025)
    for x in (-1.66, 1.70):
        opening = cq.Workplane("XY", origin=(x, 0, .20)).circle(.45).extrude(.81)
        shell = shell.cut(opening)
        lens = cq.Workplane("XY", origin=(x, 0, .20)).circle(.444).extrude(.77)
        yield "lens", lens.edges(">Z").fillet(.10).val()
    dot = cq.Workplane("XY", origin=(2.10, 1.1, .975)).circle(.12).extrude(.025)
    yield "pin_indicator", dot.val()
    yield "coating", shell.cut(dot).val()
    yield "substrate", box(0, 0, .025, 4.8, 2.8, .175).edges("|Z").fillet(.032).val()
    for n in range(1, 13):
        x = (3.5 - n if n < 7 else n - 9.5) * .75
        pad = box(x, 1 if n < 7 else -1, 0, .55, .60, .025)
        if n == 1:
            pad = pad.edges("|Z and <X and <Y").chamfer(.197)
        yield "termination", pad.val()
