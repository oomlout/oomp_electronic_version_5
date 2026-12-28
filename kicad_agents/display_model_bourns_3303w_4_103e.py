"""Bourns 3303W-4. Single slot facing up, wiper contact at the back."""
PART = "electronic_potentiometer_trimmer_3_mm_10000_ohm_bourns_3303w_4_103e"
PACKAGE = "bourns_3303w_4_103e"
BOUNDS = [3., 3.50, 1.30]
PAGE = 2
MARKING = dict(policy="verified_literal", text="14", maximum_width_mm=.38,
               maximum_height_mm=.27, physical_aspect=True)
INK = ("plastic", [.013, .011, .009], .48)
MATERIALS = {
    "coating": ("plastic", [.76, .72, .63], .52),
    "termination": ("metal", [.68, .66, .63], .31),
    "lens": ("metal", [.50, .48, .46], .26),
    "ceramic": ("plastic", [.054, .039, .028], .58),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x,y,z)).box(a,b,c,centered=(True,True,False))

    def wheel(z, radius, depth):
        return cq.Workplane("XY", origin=(0,0,z)).circle(radius).extrude(depth)

    # The central texture lies entirely below the solid hub. The visible digits
    # are split across opposite corners as in the 3303W-4 top view on p. 1.
    base = box(0,-.20,.07,3.,3.10,.57).edges("|Z").chamfer(.19)
    yield "coating", base.val()
    for side in (-1, 1):
        yield "termination", box(side*.835,-1.275,0,.85,.95,.07).edges("|Z").fillet(.045).val()
    tail = box(0,.95,0,1.45,1.60,.07).edges("|Z").fillet(.06)
    yield "termination", tail.union(box(0,1.52,.07,.72,.36,.48)).val()
    yield "ceramic", wheel(.64,1.34,.13).val()
    rotor = wheel(.77,1.28,.53).edges(">Z").fillet(.06)
    rotor = rotor.cut(box(0,0,1.04,1.90,.50,.42)).cut(wheel(.96,.35,.42))
    rotor = rotor.cut(wheel(1.17,1.12,.20).cut(wheel(1.15,.79,.33)).intersect(box(0,.88,1.16,1.36,.88,.25)))
    yield "lens", rotor.val()
    one = [(-.092,.045),(-.015,.145),(.04,.145),(.04,-.145),(-.015,-.145),(-.015,.062),(-.066,.007)]
    four = [(-.113,-.075),(-.113,-.022),(.009,.145),(.073,.145),(.073,-.028),
            (.107,-.028),(.107,-.075),(.073,-.075),(.073,-.145),(.017,-.145),(.017,-.075)]
    for x, shape in zip((-1.18,1.18), (one, four)):
        ink = cq.Workplane("XY", origin=(x,1.04,.64)).polyline(shape).close().extrude(.006)
        if x > 0:
            counter = cq.Workplane("XY", origin=(x,1.04,.63)).polyline(
                [(-.056,-.028),(.017,.071),(.017,-.028)]).close().extrude(.025)
            ink = ink.cut(counter)
        yield "pin_indicator", ink.val()
