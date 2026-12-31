"""MPL3115A2, NXP 98ASA00260D. Component view rotated clockwise from Fig. 11."""
PART = "electronic_ic_sensor_barometric_pressure_lga_8_nxp_mpl3115a2r1"
PACKAGE = "nxp_lga_8_3x5"
BOUNDS = [5., 3., 1.1]
PAGE = 39
MATERIALS = {
    "coating": ("metal", [.57, .56, .54], .37),
    "ceramic": ("plastic", [.038, .032, .028], .47),
    "termination": ("metal", [.70, .49, .17], .30),
    "pin_indicator": ("plastic", [.015, .013, .011], .51),
}


def solids():
    import cadquery as cq

    # The hole centre is 1.3 mm from the short edge of the package.
    yield "ceramic", cq.Workplane("XY").box(5, 3, .22).edges("|Z").fillet(.045).translate((0, 0, .15)).val()
    lid = (cq.Workplane("XY").box(4.55, 2.55, .84)
           .edges("|Z").fillet(.32).edges(">Z").fillet(.16)
           .faces(">Z").workplane().center(-1.2, 0).hole(.5)
           .translate((0, 0, .68)))
    yield "coating", lid.val()
    yield "pin_indicator", (cq.Workplane("XY", origin=(2.30, 1.30, .26))
                            .circle(.10).extrude(.006).val())
    for x in (-1.875, -.625, .625, 1.875):
        for y in (-1, 1):
            yield "termination", (cq.Workplane("XY").box(.5, .8, .04)
                                  .edges("|Z").fillet(.035).translate((x, y, .02)).val())
