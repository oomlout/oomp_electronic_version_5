"""TDK MLZ2012M100WT000, p. 11 thick variant. Finish and edge radii illustrative."""
PART = "electronic_inductor_0805_10_micro_henry_tdk_mlz2012m100wt000"
PACKAGE = "tdk_mlz2012m100w"
PAGE = 11
BOUNDS = [2., 1.25, 1.25]
MATERIALS = {"coating": ("plastic", [.039, .035, .035], .46),
             "termination": ("metal", [.67, .65, .62], .32)}


def solids():
    import cadquery as cq

    yield "coating", (cq.Workplane("XY").box(1., 1.21, 1.21)
                      .edges("|X").fillet(.046).translate((0, 0, .625))).val()
    for x in (-.75, .75):
        yield "termination", (cq.Workplane("XY").box(.5, 1.25, 1.25)
                              .edges().fillet(.034).translate((x, 0, .625))).val()
