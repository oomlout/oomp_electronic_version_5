"""C707 10M006 512 2, sheet 1. Empty, closed SIMLOCK, hinge at -X."""
PART = "electronic_connector_sim_card_surface_mount_6_pin_hinged_amphenol_c707_10m006_512_2"
PACKAGE = "c707_10m006_512_2"
BOUNDS = [30.1, 17.2, 2.5]
PAGE = 1
MARKING = dict(policy="illustrative_literal", text="AMPHENOL\nSIMLOCK®", physical_aspect=True,
               maximum_width_mm=8.1, maximum_height_mm=2.9, offset_x_mm=-3.2, offset_y_mm=4.92)
INK = ("plastic", [.048, .048, .052], .37)
MATERIALS = {"coating": ("plastic", [.019, .020, .023], .42),
             "ceramic": ("plastic", [.013, .014, .018], .43),
             "termination": ("metal", [.68, .67, .65], .29),
             "pin_indicator": ("metal", [.83, .55, .18], .28),
             "legends": INK}


def solids():
    import cadquery as cq

    def block(x, y, z, a, b, c):
        return (cq.Workplane("XY", origin=(x, y, z))
                .box(a, b, c, centered=(True, True, False))
                .edges("|Z").fillet(.13))

    yield "ceramic", block(-.65, 0, .07, 20.3, 15.1, .58).val()
    for s in (-1, 1):
        yield "ceramic", block(0, s*7.77, .07, 30.1, 1.66, 1.15).val()
        yield "ceramic", block(12.30, s*5.93, .07, 5.50, 2.22, 1.17).val()
        yield "ceramic", block(-13.63, s*6.57, .07, 2.84, 2.35, 2.19).val()
        yield "ceramic", block(-10.64, s*6.66, 1.25, 6.28, 1.06, .92).val()
        yield "ceramic", block(.2, s*7.55, 1.22, 16.62, .87, 1.28).val()
        yield "ceramic", block(8.67, s*6.36, 1.20, 2.12, 2.92, 1.17).val()
        yield "termination", block(-11.97, s*7.17, 2.18, 1.52, .91, .16).val()
    yield "ceramic", (cq.Workplane("XZ", origin=(-13.55, 6.49, 1.24))
                      .circle(1.14).extrude(12.98).edges().fillet(.07).val())
    lid = (cq.Workplane("XY", origin=(0, 0, 1.82))
           .polyline([(-8.05, -7.34), (6.82, -7.34), (7.50, -6.66),
                      (7.50, 5.03), (5.24, 7.34), (-8.05, 7.34)])
           .close().extrude(.64).edges("|Z").fillet(.19))
    for x, sign in [(-5.55, -1), (2.07, 1)]:
        lid = lid.cut(cq.Workplane("XY", origin=(x, -1.375, 1.7))
                      .slot2D(8.45, 3.28, 90).extrude(1.0))
        for y in (-3.915, -1.375, 1.165):
            profile = [(x+sign*u, z) for u, z in [
                (-1.02, .94), (-.35, 1.34), (.21, 1.34), (2.62, .65),
                (2.62, .83), (.23, 1.53), (-.40, 1.53), (-1.02, 1.16)]]
            yield "pin_indicator", (cq.Workplane("XZ", origin=(0, y+.48, 0))
                                    .polyline(profile).close().extrude(.96)
                                    .edges("|Y").fillet(.066).val())
            yield "termination", block(sign*12.22, y, 0, 2.36, .97, .17).val()
            yield "termination", block(sign*10.77, y, .11, 1.0, .62, .57).val()
    yield "coating", lid.edges(">Z").fillet(.07).val()
    for y in (-4.73, 3.11):
        yield "legends", (cq.Workplane("XY").text("OPEN", 1.20, .04, font="Arial", kind="bold")
                          .rotate((0, 0, 0), (0, 0, 1), 90).translate((5.89, y, 2.46)).val())
    yield "legends", (cq.Workplane("XY", origin=(0, 0, 2.46))
                      .polyline([(4.99, -.77), (6.66, -2.39), (6.66, .85)])
                      .close().extrude(.04).val())
