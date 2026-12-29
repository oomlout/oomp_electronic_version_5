"""Bourns 4606X bussed network, page 1 typical side legend."""
PART = "electronic_resistor_array_5_x_sip_bussed_330_ohm_6_pin_bourns_4606x_101_331lf"
PACKAGE = "bourns_4606x_101_331lf"
BOUNDS = [15.18, 2.49, 8.38]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.91, .49, .038], .30),
             "termination": ("metal", [.65, .64, .60], .29),
             "legend": ("plastic", [.048, .022, .008], .48)}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY").box(15.18, 2.48, 3.94).edges().fillet(.48).translate((0, 0, 6.41))
    for i in range(6):
        x = (i - 2.5) * 2.54
        pin = cq.Workplane("XY").box(.5, .254, 3.55).translate((x, 0, 1.775))
        neck = cq.Workplane("XY").box(.91, .254, 1.41).translate((x, 0, 4.005))
        yield "termination", pin.union(neck).val()
        if i < 5:
            gap = cq.Workplane("XZ", origin=(x + 1.27, 2, 3.55)).circle(1.24).extrude(4)
            body = body.cut(gap)
    yield "coating", body.val()
    face = cq.Workplane("XZ", origin=(0, -1.235, 0))
    yield "legend", face.center(-6.35, 5.60).circle(.28).extrude(.015).val()
    word = face.center(-1.08, 6.91).text("6X-1-331", 1.7, .015, font="Arial", combine=False)
    yield "legend", word.val()
