"""TE 292303 sheet 1. Board at z = 3.61. Insertion face at y = -7."""
PART = "electronic_connector_usb_a_through_hole_4_pin_right_angle_gold_te_connectivity_292303_1"
PACKAGE = "te_292303_1"
BOUNDS = [14.50, 14., 10.62]
PAGE = 1
MATERIALS = {
    "termination": ("metal", [.69, .69, .68], .26),
    "ceramic": ("plastic", [.012, .013, .016], .37),
    "pin_indicator": ("metal", [.91, .59, .18], .22),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h)

    def spring(x, z, a, b, thickness):
        return (cq.Workplane("XY", origin=(x,0,z))
                .polyline([(-a,.85),(-b,-5.58),(b,-5.58),(a,.85)]).close()
                .extrude(thickness).edges("|Z").fillet(.28))

    shell = box(0,0,6.91,13.46,14.,6.29).edges("|Y").fillet(.6)
    shell = shell.cut(box(0,0,6.91,12.50,15.,5.12).edges("|Y").fillet(.33))
    for s in (-1, 1):
        x = s*3.0
        for z in (3.73, 9.43):
            shell = shell.cut(spring(x,z,1.85,.85,.75))
            tab = spring(x,z+.12,1.39,.49,.38)
            tab = tab.cut(box(x,-4.56,5 if z<5 else 10,.65,.53,3))
            yield "termination", tab.val()
        shell = shell.cut(box(s*6.57,-2.1,6.91,1.32,6.1,2.6))
        yield "termination", box(s*6.55,-2.22,6.91,.25,5.87,1.47).edges("|X").fillet(.28).val()
        yield "termination", box(s*6.94,-6.80,6.91,.62,.40,3.84).edges("|X").fillet(.14).val()
        yield "termination", box(0,-6.80,6.91+s*3.41,11.42,.40,.60).edges("|X").fillet(.12).val()
        stake = (cq.Workplane("YZ", origin=(s*6.57-.16,3.28,0))
                 .polyline([(-.47,0),(.47,0),(.95,2.5),(.95,4.1),(-.95,4.1),(-.95,2.5)])
                 .close().extrude(.32).edges("|X").fillet(.15))
        yield "termination", stake.val()
    yield "termination", shell.val()
    yield "ceramic", box(0,4.01,6.91,12.48,5.97,5.1).edges("|Y").fillet(.34).val()
    yield "ceramic", box(0,-2.56,8.18,11.48,7.16,1.9).edges("|Y").fillet(.20).val()
    for x in (-3.5, -1., 1., 3.5):
        length = 6.78 if abs(x)>2 else 5.79
        yield "pin_indicator", box(x,1.02-length/2,7.05,1.065,length,.36).edges("|X").fillet(.14).val()
        yield "termination", box(x,5.99,2.19,.62,.28,2.84).edges("<Z").chamfer(.11).val()
