"""ROHM EMT3F flat leads. RE1C002UN Rev.001 pp. 1, 10. Dimensions in mm."""
PART = "electronic_transistor_sot_416fl_mosfet_n_channel_enhancement_mode_20_volt_200_milliamp_rohm_re1c002untcl"
PACKAGE = "emt3f"
BOUNDS = [1.6, 1.6, .75]
PAGE = 1
MARKING = dict(policy="verified_literal", text="QR", maximum_width_mm=.88, maximum_height_mm=.43)
MATERIALS = {
    "coating": ("plastic", [.016, .019, .024], .30),
    "termination": ("metal", [.68, .69, .7], .24),
}


def solids():
    import cadquery as cq

    # The moulding narrows at the top. Contacts are flat, not gull-wing.
    body = (cq.Workplane("XY", origin=(0, 0, .05)).rect(1.60, .86).extrude(.08)
            .faces(">Z").workplane().rect(1.60, .86)
            .workplane(offset=.62).rect(1.49, .76).loft()
            .edges(">Z").fillet(.025))
    for x, side in ((-.5, -1), (.5, -1), (0, 1)):
        tab = (cq.Workplane("XY").box(.285, .45, .13)
               .edges("|Z").fillet(.024).translate((x, side * .575, .065)))
        body = body.cut(tab)
        yield "termination", tab.val()
    yield "coating", body.val()
