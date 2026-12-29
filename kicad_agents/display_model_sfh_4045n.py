"""Side-looking SFH 4045N, OSRAM v1.6 p. 7. Lens at -Y, cathode to left."""
PART = "electronic_led_chipled_lens_infrared_940_nm_osram_sfh_4045n"
PACKAGE = "sfh_4045n"
PAGE = 7
BOUNDS = [3., 2.65, 1.2]
MATERIALS = {
    "carrier": ("plastic", [.85, .81, .74], .45),
    "resin": ("lens", [.97, .95, .92], .15),
    "termination": ("metal", [.87, .57, .21], .29),
    "indicator": ("plastic", [.046, .12, .073], .42),
    "die": ("metal", [.25, .22, .2], .35),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    def relief(x):
        return cq.Workplane("XZ", origin=(x, .6, -.1)).circle(.26).extrude(1.2)

    board = box(0, 0, .6, 2.96, 1.06, 1.16)
    for sign in (-1, 1):
        cut = relief(sign*1.25)
        front = box(sign*1.205, -.54, .6, .59, .02, 1.2)
        rear = box(sign*1., .54, .6, 1., .02, 1.2)
        floor = box(sign*1.25, 0, .01, .5, 1.06, .02)
        yield "termination", front.union(floor).union(rear).cut(cut).val()
        board = board.cut(cut)
    yield "carrier", board.val()
    yield "indicator", box(-.28, .54, .6, .23, .02, 1.16).val()
    die = box(0, -.58, .6, .2, .10, .2)
    yield "die", die.val()
    base = (cq.Workplane("XZ", origin=(0, -.53, .6)).rect(1.62, 1.2)
            .workplane(offset=.87).rect(1.4, 1.2).loft())
    cap = cq.Workplane("XY", origin=(0, -1.4, .6)).sphere(.7)
    lens = base.union(cap).intersect(box(0, -1.32, .6, 2., 1.58, 1.2))
    yield "resin", lens.cut(die).val()
