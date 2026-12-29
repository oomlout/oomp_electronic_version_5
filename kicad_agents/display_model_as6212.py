"""AS6212 WLCSP as seen from above. DS000677 figs. 37 and 38."""
PART = "electronic_ic_sensor_temperature_digital_wlcsp_6_ams_as6212_awlt_s"
PACKAGE = "as6212_wlcsp6"
BOUNDS = [1.49, 1.025, .6]
PAGE = 35
MARKING = dict(policy="verified_literal", text="AS6212", physical_aspect=True,
               maximum_width_mm=1., maximum_height_mm=.204, offset_y_mm=-.185)
INK = ("plastic", [.54, .52, .47], .44)
MATERIALS = {
    "coating": ("plastic", [.021, .020, .033], .34),
    "termination": ("metal", [.62, .64, .67], .26),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY", origin=(0,0,.20)).box(1.49,1.025,.399,centered=(True,True,False))
    yield "coating", body.edges("|Z").fillet(.009).val()
    yield "pin_indicator", cq.Workplane("XY",origin=(-.46,.185,.599)).circle(.086).extrude(.001).val()
    for x in (-.4,0,.4):
        for y in (-.2,.2):
            ball = cq.Workplane("XY",origin=(x,y,.125)).sphere(.125)
            yield "termination", ball.cut(body).val()
