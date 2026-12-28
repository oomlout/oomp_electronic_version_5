"""Nexperia NX1029X Fig. 30, millimetres."""
PART = "electronic_transistor_sot_666_mosfet_dual_n_p_channel_enhancement_mode_60_volt_50_volt_nexperia_nx1029x_115"
PACKAGE = "sot_666"
BOUNDS = [1.6, 1.6, .55]
PAGE = 2
MARKING = dict(policy="verified_literal", text="AD", physical_aspect=True,
               rotation_degrees=270, maximum_width_mm=.68, maximum_height_mm=.34)
INK = ("plastic", [.45, .43, .39], .47)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    base = cq.Workplane("XY").rect(1.2, 1.6).extrude(.13)
    cap = (cq.Workplane("XY", origin=(0, 0, .13)).rect(1.2, 1.6)
           .workplane(offset=.42).rect(1.09, 1.49).loft())
    body = base.union(cap)
    for sign in (-1, 1):
        for y in (-.5, 0, .5):
            lead = cq.Workplane("XY", origin=(sign*.65, y, .065)).box(.3, .22, .13)
            yield "termination", lead.val()
            body = body.cut(lead)
    dot = cq.Workplane("XY", origin=(-.42, .62, .54)).circle(.06).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
