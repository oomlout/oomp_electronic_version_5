"""Mini-Circuits XX211 gull-wing case. No speculative central part legend."""
PART = "electronic_ic_rf_power_splitter_combiner_xx211_mini_circuits_bp2g1_plus"
PACKAGE = "xx211"
PAGE = 1
BOUNDS = [5.33, 6.35, 1.96]
MATERIALS = {"coating": ("plastic", [.023, .022, .025], .48),
             "termination": ("metal", [.64, .64, .63], .32),
             "legend": ("plastic", [.32, .28, .21], .52)}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .24)).rect(5.13, 3.94)
            .workplane(offset=.70).rect(5.33, 4.14)
            .workplane(offset=.23).rect(5.33, 4.14)
            .workplane(offset=.784).rect(5.13, 3.94).loft(ruled=True))
    index = cq.Workplane("XY", origin=(-1.905, -1.43, 1.88)).circle(.24).extrude(.12)
    yield "coating", body.cut(index).val()
    for i in range(4):
        strap = (cq.Workplane("YZ", origin=((i-1.5)*1.27-.215, 0, 0))
                 .polyline([(2.07, .94), (2.19, .94), (2.3, .10), (2.415, 0),
                            (3.175, 0), (3.175, .23), (2.53, .23),
                            (2.42, 1.07), (2.305, 1.17), (2.07, 1.17)])
                 .close().extrude(.43).edges("|X").fillet(.042))
        yield "termination", strap.val()
        yield "termination", strap.mirror("XZ").val()
    for x, y, text in ((-.65, .91, "MCL"), (-.28, -.89, "+")):
        face = cq.Workplane("XY", origin=(x, y, 1.954))
        for glyph in face.text(text, .96, .006, font="Arial", combine=False).val().Solids():
            yield "legend", glyph
