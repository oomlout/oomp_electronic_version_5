"""onsemi UDFN6 CASE 517DP, p. 10."""
PART = "electronic_ic_logic_single_schmitt_trigger_inverter_udfn_6_onsemi_nc7sz14fhx"
PACKAGE = "nc7sz14fhx"
BOUNDS = [1., 1., .5]
PAGE = 1
MARKING = dict(policy="verified_literal", text="B6", physical_aspect=True,
               maximum_width_mm=.34, maximum_height_mm=.19, offset_x_mm=-.115, offset_y_mm=.13)
INK = ("plastic", [.52, .49, .45], .48)
MATERIALS = {
    "coating": ("plastic", [.019, .019, .022], .51),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    for x in (-.35, 0., .35):
        for s in (-1, 1):
            pt = cq.Workplane("XY", origin=(x,s*.30,0))
            if x < 0 and s < 0:
                pad = pt.polyline([(-.07,-.15),(.07,-.15),(.07,.20),(.005,.20),(-.07,.125)]).close().extrude(.025)
            else:
                pad = pt.rect(.14,.30).extrude(.025)
            yield "termination", pad.val()
    body = cq.Workplane("XY", origin=(0,0,.025)).rect(1.,1.).extrude(.475).edges("|Z").fillet(.021)
    index = cq.Workplane("XY", origin=(-.20,-.339,.495)).rect(.254,.082).extrude(.005)
    yield "coating", body.cut(index).val()
    yield "pin_indicator", index.val()
