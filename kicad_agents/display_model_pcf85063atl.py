"""NXP SOT1197-1. Fig. 33 rotated into the pin diagram frame of fig. 3."""
PART = "electronic_ic_clock_management_real_time_clock_calendar_dfn_10_ep_nxp_pcf85063atl_1_118"
PACKAGE = "pcf85063atl"
PAGE = 44
BOUNDS = [2.60, 2.60, .50]
MARKING = dict(policy="verified_literal", text="063A", maximum_width_mm=1.36,
               maximum_height_mm=.39, rotation_degrees=270, offset_x_mm=.56)
INK = ("plastic", [.45, .42, .40], .53)
MATERIALS = {"coating": ("plastic", [.029, .027, .033], .54),
             "termination": ("metal", [.74, .72, .70], .32)}


def solids():
    import cadquery as cq

    resin = (cq.Workplane("XY", origin=(0, 0, .02))
             .box(2.6, 2.6, .48, centered=(True, True, False))
             .edges("|Z").fillet(.04).edges(">Z").fillet(.035))
    resin = resin.cut(cq.Workplane("XY", origin=(-.86, .86, .482)).circle(.119).extrude(.04))
    pad = (cq.Workplane("XY").polyline([(-.625, .89), (-.44, 1.075), (.625, 1.075),
                                         (.625, -1.075), (-.625, -1.075)]).close().extrude(.127))
    yield "termination", pad.val()
    resin = resin.cut(pad)
    for x in (-1.125, 1.125):
        for n in range(-2, 3):
            lead = (cq.Workplane("XY", origin=(x, n*.50, 0))
                    .box(.35, .25, .127, centered=(True, True, False)))
            resin = resin.cut(lead)
            yield "termination", lead.val()
    yield "coating", resin.val()
