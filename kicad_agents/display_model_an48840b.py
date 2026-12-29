"""Panasonic SMINI-5DA flat-lead package, top view per SPC00018BEB p.1."""
PART = "electronic_ic_sensor_bipolar_hall_effect_switch_smini_5da_panasonic_an48840b_nl"
PACKAGE = "smini_5da"
BOUNDS = [2., 2.1, .8]
PAGE = 1
MATERIALS = {"body": ("plastic", [.033, .032, .031], .44),
             "termination": ("metal", [.69, .68, .66], .27)}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .05)).rect(2., 1.65)
            .workplane(offset=.75).rect(1.84, 1.49).loft().edges(">Z").fillet(.025))
    for x, y in ((-.65, -.89), (0, -.89), (.65, -.89), (.65, .89), (-.65, .89)):
        pad = cq.Workplane("XY", origin=(x, y, .055)).box(.22, .32, .11)
        body = body.cut(pad)
        yield "termination", pad.edges("|Z").fillet(.012).val()
    yield "body", body.val()
