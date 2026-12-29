"""Vishay 83752 p.5 straight leads, optical face up with anode at left."""
PART = "electronic_sensor_reflective_phototransistor_through_hole_vishay_tcrt1000"
PACKAGE = "tcrt1000"
BOUNDS = [7., 16., 2.5]
PAGE = 5
MATERIALS = {
    "coating": ("plastic", [.021, .018, .025], .47),
    "window": ("lens", [.012, .009, .019], .19),
    "termination": ("metal", [.71, .70, .66], .35),
}


def solids():
    import cadquery as cq

    case = cq.Workplane("XY", origin=(0,6,1.25)).box(7.,4.,2.5).edges().fillet(.068)
    for x in (-1.27,1.27):
        opening = cq.Workplane("XY", origin=(x,6.2,2.35)).circle(.90).extrude(.18)
        case = case.cut(opening)
        yield "window", cq.Workplane("XY", origin=(x,6.2,2.35)).circle(.892).extrude(.147).val()
    yield "coating", case.val()
    for x in (-2.54,-1.27,1.27,2.54):
        # Four stamped terminals, the stop ears point away from each pair.
        s = 1 if x in (-1.27,2.54) else -1
        outline = [(-.25,-8),(.25,-8),(.25,1.9),(.75,1.9),(.75,2.51),
                   (.25,2.51),(.25,3.3),(.406,4),(-.406,4),(-.25,3.3),
                   (-.25,2.51),(-.34,2.51),(-.34,1.9),(-.25,1.9)]
        pin = cq.Workplane("XY", origin=(x,0,1.05)).polyline([(s*u,v) for u,v in outline])
        yield "termination", pin.close().extrude(.3).edges("|Z").fillet(.025).val()
