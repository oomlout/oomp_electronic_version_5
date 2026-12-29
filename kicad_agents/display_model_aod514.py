"""AOS TO252 per PO-00009 X, nominal size. Lead bends and tab relief illustrative."""
PART = "electronic_transistor_to_252_mosfet_n_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aod514"
PACKAGE = "to_252_dpak"
BOUNDS = [10.033, 6.604, 2.286]
PAGE = 1
MARKING = dict(policy="verified_literal", text="D514", physical_aspect=True,
               maximum_width_mm=2.88, maximum_height_mm=.71, rotation_degrees=270,
               offset_x_mm=1.86, offset_y_mm=-1.07)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
}


def solids():
    import cadquery as cq
    body = (cq.Workplane("XY", origin=(0, 0, .07)).rect(5.93, 6.42)
            .workplane(offset=1.01).rect(6.096, 6.604)
            .workplane(offset=1.206).rect(5.83, 6.32).loft(ruled=True)
            .edges(">Z").fillet(.08))
    half = [(-1.185, 2.413), (2.84, 2.413), (3.22, 2.67), (3.46, 2.67),
            (3.6, 2.36), (4.064, 2.36)]
    tab = (cq.Workplane("XY").polyline(half + [(x, -y) for x, y in reversed(half)])
           .close().extrude(.508).edges("|Z").fillet(.065))
    yield "termination", tab.val()
    body = body.cut(tab)
    for y in (-2.286, 0., 2.286):
        sketch = cq.Workplane("XZ", origin=(0, y + .381, 0))
        if y:
            metal = (sketch.moveTo(-5.969, 0).lineTo(-4.449, 0)
                     .radiusArc((-3.869, .58), -.58).lineTo(-3.869, .953)
                     .radiusArc((-3.781, 1.041), .088).lineTo(-2.8, 1.041)
                     .lineTo(-2.8, 1.549).lineTo(-3.781, 1.549)
                     .radiusArc((-4.377, .953), -.596).lineTo(-4.377, .58)
                     .radiusArc((-4.449, .508), .072).lineTo(-5.969, .508).close())
        else:
            metal = sketch.center(-3.324, 1.295).rect(1.048, .508)
        lead = metal.extrude(.762).edges("|Y").fillet(.032)
        body = body.cut(lead)
        yield "termination", lead.val()
    yield "coating", body.val()
