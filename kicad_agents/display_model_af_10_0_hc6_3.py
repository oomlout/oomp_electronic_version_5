"""SHOU HAN AF 10.0 HC6.3 drawing A/2. Shield row at Y=0, mating face at Y=-8.5."""
PART = "electronic_connector_usb_a_through_hole_4_pin_right_angle_gold_shou_han_af_10_0_hc6_3"
PACKAGE = "af_10_0_hc6_3"
BOUNDS = [14.6, 10., 8.9]
PAGE = 1
MATERIALS = {
    "termination": ("metal", [.72, .71, .69], .26),
    "ceramic": ("plastic", [.023, .021, .026], .39),
    "pin_indicator": ("metal", [.91, .63, .24], .27),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    shell = box(0, -3.5, 6.05, 13.2, 10., 5.7).edges("|Y").fillet(.52)
    shell = shell.cut(box(0, -3.5, 6.05, 12.6, 11., 5.1).edges("|Y").fillet(.22))
    for s in (-1, 1):
        x = s * 3.13
        for z in (3.35, 8.75):
            shell = shell.cut(box(x, -3.3, z, 3.52, 7.92, .8).edges("|Z").fillet(.43))
            spring = (cq.Workplane("XY", origin=(x, 0, z-.15))
                      .polyline([(-1.48,-7.32),(1.48,-7.32),(.86,-1.),(-.86,-1.)])
                      .close().extrude(.3).edges("|Z").fillet(.21))
            yield "termination", spring.cut(box(x, -1.9, z, .71, .58, 1.)).val()
        shell = shell.cut(box(s*6.45, -4.3, 6., 1., 3.6, 2.6))
        yield "termination", box(s*6.40, -4.48, 6., .3, 3.35, 1.86).edges("|X").fillet(.28).val()
        yield "termination", box(s*6.94, -6.75, 6., .72, 3.5, 3.15).edges("|X").fillet(.15).val()
        pin = (cq.Workplane("YZ", origin=(s*6.4-.15, 0, 0))
               .polyline([(-.62,3.5),(-.62,1.58),(-.78,1.25),(-.41,.30),(.41,.30),
                          (.78,1.25),(.62,1.58),(.62,3.5)]).close().extrude(.30))
        yield "termination", pin.cut(box(s*6.4, 0., .68, .8, .24, 1.15)).val()
    yield "termination", shell.val()
    yield "ceramic", box(0, .31, 6.05, 12.53, 2.36, 5.09).edges("|Y").fillet(.23).val()
    yield "ceramic", box(0, .41, 2.9, 11.34, 2.18, .6).edges("|Z").fillet(.14).val()
    yield "ceramic", box(0, -4.32, 7.35, 11.47, 6.94, 1.95).edges("<Y").chamfer(.18).val()
    for x in (-3.5, -1., 1., 3.5):
        reach = 6.41 if abs(x) > 2 else 5.56
        yield "pin_indicator", box(x, -.87-reach/2, 6.26, 1.09, reach, .25).edges("|X").fillet(.11).val()
        yield "termination", box(x, 1.36, 1.45, .52, .25, 2.9).edges("<Z").chamfer(.09).val()
