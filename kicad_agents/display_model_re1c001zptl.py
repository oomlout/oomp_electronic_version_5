"""ROHM RE1C001ZP p. 1 with EMT3F display geometry from RE1C002UN p. 10."""
PART = "electronic_transistor_sot_416fl_mosfet_p_channel_enhancement_mode_20_volt_100_milliamp_rohm_re1c001zptl"
PACKAGE = "emt3f"
BOUNDS = [1.6, 1.6, .75]
PAGE = 1
MARKING = dict(policy="verified_literal", text="RX", maximum_width_mm=.85,
               maximum_height_mm=.41, offset_x_mm=-.15, physical_aspect=True)
INK = ("plastic", [.57, .50, .36], .55)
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
