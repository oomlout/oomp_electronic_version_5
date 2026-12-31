"""RN-131G display model. Roving Networks RN-131-DS v3.2r. Photo and specifications pp. 1–3, pin table pp. 5–6, module and pads p. 7, antenna and reflow pp. 8–11, order p. 16."""
PART = "electronic_module_wifi_802_11_b_g_roving_networks_rn_131g"
PACKAGE = "roving_networks_rn131g"
BOUNDS = [20.0, 37.0, 3.5]
PAGE = 7
MATERIALS = {"coating": ("plastic", [.010, .033, .13], .37),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["gold"] = ("metal", [.82, .54, .19], .31)
MATERIALS["antenna"] = ("plastic", [.018,.025,.085], .26)
MATERIALS["ceramic"] = ("plastic", [.80,.76,.66], .43)
MATERIALS["paper"] = ("plastic", [.86,.82,.77], .55)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    yield "coating", box(0, 0, .07, 20., 37., .73, .033)
    # Under-module pads, shown inside the envelope of the laminate.
    for side in (-1, 1):
        for i in range(13):
            yield "gold", box(side*9.45, 7.5 - 2*i, 0, 1., 1., .07, .015)
    for y in (-18., 10.):
        for i in range(9):
            yield "gold", box(-8 + 2*i, y, 0, 1., 1., .07, .015)
    yield "termination", box(0, -4.05, .80, 18.86, 27.76, 2.50, .135)
    yield "termination", box(0, -4.05, 3.15, 19.15, 28.06, .29, .128)
    yield "paper", box(0, -4.05, 3.44, 18.23, 27.15, .06, .021)
    yield "antenna", box(-2.51, 15.8, .80, 12.75, 3.91, 2.23, .18)
    for x in (-8.76, 3.74):
        yield "termination", box(x, 15.80, .80, .44, 3.97, 2.25, .068)
    yield "ceramic", box(7.5, 16., .8, 3., 3., .56, .105)
    yield "gold", disc(7.5, 16., 1.36, 1.09, 1.13).cut(disc(7.5, 16., 1.39, .85, 1.2))
    yield "ceramic", disc(7.5, 16., 1.39, .85, .35)
    yield "gold", disc(7.5, 16., 1.74, .15, .62)
