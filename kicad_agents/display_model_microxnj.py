"""SHOU HAN MICRO XNJ, A067. Front slots on y=0, board z=0."""
PART = "electronic_connector_micro_usb_surface_mount_5_pin_right_angle_shou_han_microxnj"
PACKAGE = "shou_han_microxnj"
BOUNDS = [7.90, 5.95, 3.80]
PAGE = 1
MATERIALS = {"termination": ("metal", [.71, .70, .68], .27),
             "ceramic": ("plastic", [.023, .022, .021], .32),
             "pin_indicator": ("metal", [.87, .57, .17], .25)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    def profile(y, expand):
        a = expand
        side = [(3.75+a, 2.22+a), (3.75+a, .84), (2.91+a, -a)]
        return (cq.Workplane("XZ", origin=(0, y, 0))
                .polyline(side + [(-x, z) for x, z in reversed(side)]).close())

    def lip(a):
        return cq.Solid.makeLoft([profile(y, a+b).val() for y, b in
                                 [(-2.12, 0), (-2.77, .20)]], True)

    shell = profile(2.98, 0).extrude(5.10).edges("|Y").fillet(.24)
    shell = shell.cut(profile(3.05, -.30).extrude(5.24).edges("|Y").fillet(.09))
    yield "termination", lip(0).cut(lip(-.27))
    for s in (-1, 1):
        x = s*2.4
        opening = box(x, -.18, 2.1, .78, 1.48, .75).edges("|Z").fillet(.15)
        shell = shell.cut(opening).cut(box(x, -.61, 2.1, 1.0, .48, .85))
        yield "termination", box(x, -.76, 2.22, .68, .27, .20).edges("|X").fillet(.07).val()
        yield "termination", box(3.6*s, 0, .13, .30, .89, 2.62).edges("|X").fillet(.33).val()
        yield "termination", box(2.425*s, 2.68, .04, .36, .35, 2.44).edges("|X").fillet(.14).val()
        yield "termination", box(0, -2.64, 1.17+s*1.31, 6.15, .26, .28).edges("|X").fillet(.08).val()
    shell = shell.cut(box(0, 2.51, 2.19, 4.48, .40, .75).edges("|Z").fillet(.19))
    yield "termination", shell.val()
    yield "ceramic", box(0, 2.27, 1.11, 6.02, 1.40, 1.62).edges("|Y").fillet(.23).val()
    yield "ceramic", box(0, -.36, 1.46, 3.40, 3.94, .52).edges("|Z").fillet(.10).val()
    for x in (-1.30, -.65, 0, .65, 1.30):
        yield "pin_indicator", box(x, -.32, 1.13, .25, 3.8, .14).edges("|X").fillet(.05).val()
        yield "termination", box(x, 3.025, .38, .25, .31, .76).edges("|X").fillet(.07).val()
