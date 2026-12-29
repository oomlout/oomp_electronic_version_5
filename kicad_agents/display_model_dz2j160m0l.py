"""Panasonic SMini2-F5-B with unequal flat leads and a cathode stripe."""
PART = "electronic_diode_zener_smini2_f5_b_panasonic_dz2j160m0l"
PACKAGE = "dz2j160m0l"
BOUNDS = [2.5, 1.25, .70]
PAGE = 1
MARKING = dict(policy="verified_literal", text="XU", physical_aspect=True,
               maximum_width_mm=.85, maximum_height_mm=.56, offset_x_mm=.14)
INK = ("plastic", [.74, .71, .63], .51)
MATERIALS = {"coating": ("plastic", [.021, .022, .024], .44),
             "termination": ("metal", [.56, .53, .50], .32),
             "pin_indicator": INK}


def solids():
    import cadquery as cq
    for side, w in ((-1, .50), (1, .35)):
        yield "termination", cq.Workplane("XY", origin=(side*.975, 0, .065)).box(.55, w, .13).val()
    body = (cq.Workplane("XY", origin=(0, 0, .025)).rect(1.7, 1.25)
            .extrude(.105).faces(">Z").workplane().rect(1.7, 1.25).extrude(.568, taper=5))
    yield "coating", body.val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-.51, 0, .699)).box(.09, 1.14, .002).val()
