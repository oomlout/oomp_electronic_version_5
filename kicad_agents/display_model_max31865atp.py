"""Maxim T2055+5. Use the code-specific terminal length in 21-0140 AM."""
PART = "electronic_ic_sensor_rtd_converter_tqfn_20_analog_devices_max31865atp_plus"
PACKAGE = "max31865atp"
PAGE = 25
BOUNDS = [5., 5., .75]
MARKING = dict(policy="verified_literal", text="M31865\n+", physical_aspect=True,
               maximum_width_mm=3.18, maximum_height_mm=.75,
               text_regions_mm=[["M31865", 0., 1.53, 3.18, .73], ["+", -1.31, -1.72, .43, .43]])
INK = ("plastic", [.143, .125, .095], .53)
MATERIALS = {
    "coating": ("plastic", [.018, .016, .019], .49),
    "termination": ("metal", [.74, .72, .68], .31),
}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY", origin=(0, 0, .02)).rect(5, 5).extrude(.73).edges(">Z").fillet(.034)
    paddle = (cq.Workplane("XY").polyline([(-1.625, -1.275), (-1.275, -1.625), (1.625, -1.625),
                                           (1.625, 1.625), (-1.625, 1.625)]).close().extrude(.20))
    body = body.cut(paddle)
    yield "termination", paddle.val()
    for angle in range(0, 360, 90):
        for i in range(-2, 3):
            lead = (cq.Workplane("XY").center(.65*i, -2.3).rect(.3, .4).extrude(.2)
                    .rotate((0, 0, 0), (0, 0, 1), angle))
            body = body.cut(lead)
            yield "termination", lead.val()
    yield "coating", body.val()
