"""Nidec ST-32EA p. 4 top adjust. Lower corners carry resistance digits."""
PART = "electronic_potentiometer_trimmer_3_mm_10000_ohm_nidec_components_st_32eta103"
PACKAGE = "st_32ea"
BOUNDS = [3.4, 3.5, 2.05]
PAGE = 3
MARKING = dict(policy="verified_literal", text="14", maximum_width_mm=.38,
               maximum_height_mm=.27, physical_aspect=True)
INK = ("plastic", [.015, .014, .012], .49)
MATERIALS = {"coating": ("plastic", [.025, .025, .026], .48),
             "termination": ("metal", [.56, .53, .49], .39),
             "cover": ("metal", [.64, .62, .56], .49),
             "ceramic": ("plastic", [.61, .57, .50], .45),
             "pin_indicator": INK}


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x,y,z)).box(a,b,c,centered=(True,True,False))

    # Central texture is hidden beneath the rotor. Use separate physical glyphs.
    base = box(0,0,.12,3.24,3.24,1.77).edges("|Z").chamfer(.17)
    base = base.cut(cq.Workplane('XY', origin=(0, 0, 1.53)).circle(.99).extrude(.4))
    yield "coating", base.val()
    for x,y,w in [(-1.05,-1.,.70),(1.05,-1.,.70),(0,1.,1.)]:
        j = box(x,1.45*y,0,w,.60,.12).union(box(x,1.69*y,.12,w,.12,.83))
        yield "termination", j.edges("|X and <Z").fillet(.045).val()
    lid = box(0,0,1.89,3.4,3.4,.126).edges("|Z").fillet(.29)
    lid = lid.cut(cq.Workplane("XY",origin=(0,0,1.8)).circle(1.046).extrude(.35))
    for side in (-1,1):
        lid = lid.union(box(1.66*side,0,.51,.08,1.4,1.38))
    yield "cover", lid.val()
    rotor = cq.Workplane("XY", origin=(0,0,1.53)).circle(.99).extrude(.52).edges(">Z").fillet(.035)
    cross = box(0,0,1.60,1.50,.50,.5).union(box(0,0,1.60,.50,1.90,.5))
    yield "ceramic", rotor.cut(cross).val()
    one = [(-.092,.045),(-.015,.145),(.04,.145),(.04,-.145),(-.015,-.145),(-.015,.062),(-.066,.007)]
    four = [(-.113,-.075),(-.113,-.022),(.009,.145),(.073,.145),(.073,-.028),
            (.107,-.028),(.107,-.075),(.073,-.075),(.073,-.145),(.017,-.145),(.017,-.075)]
    for x, shape in zip((-1.18,1.18), (one, four)):
        ink = cq.Workplane("XY", origin=(x,-1.,2.016)).polyline(shape).close().extrude(.006)
        if x > 0:
            counter = cq.Workplane("XY", origin=(x,-1.,2.011)).polyline(
                [(-.056,-.028),(.017,.071),(.017,-.028)]).close().extrude(.025)
            ink = ink.cut(counter)
        yield "pin_indicator", ink.val()
