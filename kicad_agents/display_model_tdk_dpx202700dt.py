"""TDK DPX202700DT-4162A1 p. 2. Corner radii and ink thickness are illustrative."""
PART = "electronic_diplexer_0805_698_to_960_mhz_1710_to_2700_mhz_tdk_dpx202700dt_4162a1"
PACKAGE = "tdk_dpx202700dt"
PAGE = 2
BOUNDS = [2., 1.25, .90]
MATERIALS = {"coating": ("plastic", [.69, .675, .61], .28),
             "ink": ("plastic", [.012, .011, .01], .59),
             "termination": ("metal", [.69, .66, .63], .34)}


def solids():
    import cadquery as cq

    yield "coating", cq.Workplane("XY").box(2., 1.22, .87).edges().fillet(.04).translate((0, 0, .45)).val()
    for x in (-.65, 0., .65):
        for side in (-1, 1):
            yield "termination", cq.Workplane("XY").box(.30, .015, .87).translate((x, side*.6175, .45)).val()
            for z in (.0075, .8925):
                pad = cq.Workplane("XY").box(.30, .20, .015).edges("|Z and " + ("<Y" if side > 0 else ">Y")).fillet(.082)
                yield "termination", pad.translate((x, side*.525, z)).val()
    yield "ink", (cq.Workplane("XY").box(.48, .48, .005)
                  .edges("|Z").fillet(.08).translate((-.62, 0, .8875))).val()
