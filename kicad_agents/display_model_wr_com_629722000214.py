"""Würth 629722000214 rev 002.000. Seat z=0, front staking line y=0."""
PART = "electronic_connector_usb_c_surface_mount_16_pin_right_angle_wurth_elektronik_629722000214"
PACKAGE = "wr_com_629722000214"
BOUNDS = [9.58, 7.91, 4.26]
PAGE = 1
MATERIALS = {"termination": ("metal", [.65, .65, .65], .26),
             "ceramic": ("plastic", [.022, .020, .018], .30),
             "pin_indicator": ("metal", [.85, .54, .15], .26)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    outer = box(0, 1.165, 1.73, 8.94, 7.53, 3.16).edges("|Y").fillet(1.36)
    cavity = box(0, 1.165, 1.73, 8.34, 7.80, 2.56).edges("|Y").fillet(1.10)
    shell = outer.cut(cavity)
    for s in (-1, 1):
        shell = shell.cut(box(s*1.88, 2.42, 3.18, .96, .60, .66).edges("|Z").fillet(.09))
        yield "termination", box(s*1.88, 2.64, 3.04, .88, .26, .25).edges("|X").fillet(.07).val()
        for y, w in ((0, .80), (4.18, 1.10)):
            tab = box(s*4.32, y, .54, .30, w, 2.98).edges("|X and <Z").fillet(.29)
            yield "termination", tab.union(box(s*4.32, y, 1.06, .30, 1.30, 1.82)).val()
        fold = box(s*4.56, 4.18, 1.10, .46, 1.62, 1.46).edges("|X").fillet(.23)
        yield "termination", fold.cut(box(s*4.56, 4.18, 1.1, .72, .86, .58)).val()
        post = cq.Workplane("XY", origin=(s*2.89, 3.68, -.65)).circle(.25).extrude(1.28)
        yield "ceramic", post.edges("<Z").fillet(.085).val()
    yield "termination", shell.val()
    yield "ceramic", box(0, 3.83, 1.73, 8.34, 2.16, 2.56).edges("|Y").fillet(1.10).val()
    yield "ceramic", box(0, .35, 1.73, 6.69, 4.84, .65).edges("|Z").fillet(.28).val()
    for s in (-1, 1):
        for x in (-2.75, -1.25, -.75, -.25, .25, .75, 1.25, 2.75):
            yield "pin_indicator", box(x, -.66, 1.73+s*.35, .24, 2.39, .05).edges("|Z").fillet(.085).val()
        for x in (.25, .75, 1.25, 1.75, 2.275, 2.525, 3.075, 3.325):
            lead = box(s*x, 4.91, .075, .24, .8, .15)
            yield "pin_indicator", lead.union(box(s*x, 4.68, .32, .24, .20, .64)).val()
