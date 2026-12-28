"""KEMET C315, display laid on back with the leads pointing down the frame."""
PART = "electronic_capacitor_2_54_mm_pitch_ceramic_radial_100_nano_farad_50_volt_kemet_c315c104m5u5ta"
PACKAGE = "kemet_c315c104m5u5ta"
BOUNDS = [3.81, 10.14, 2.54]
PAGE = 1
MATERIALS = {
    "coating": ("plastic", [.66, .32, .079], .32),
    "termination": ("metal", [.72, .72, .71], .30),
}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY").box(3.81, 3.14, 2.54).edges("|Z").fillet(.44)
    body = body.edges("not |Z").fillet(.38).translate((0, 3.50, 1.27))
    # Small meniscus at the bottom of the conformal dip.
    dip = cq.Workplane("XY").center(0, -3.98).circle(6.0).extrude(2.6)
    yield "coating", body.cut(dip).val()
    for x in (-1.27, 1.27):
        pin = cq.Workplane("XZ", origin=(x, 1.93, 1.27)).circle(.255).extrude(7.)
        yield "termination", pin.edges("<Y").fillet(.025).val()
