"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_connector_usb_type_a_surface_mount_right_angle_male_reversible_korean_hroparts_u_g_08ws_w_01"
PACKAGE = "hro_ug08ws"
BOUNDS = [12.0, 19.6, 5.3]
PAGE = 1
MATERIALS = {
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'red': ('plastic', [0.58, 0.009, 0.014], 0.32),
    'silver': ('metal', [0.87, 0.86, 0.83], 0.245),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    shell = box(0,-2.55,.8,12,14.5,4.5).edges("|Y").fillet(.27)
    shell = shell.cut(box(0,-2.55,1.06,11.48,15,3.98).edges("|Y").fillet(.12))
    for x in (-3,3):
        shell = shell.cut(box(x,-3.65,.5,2,2,5).edges("|Z").fillet(.21))
    yield "termination", shell.val()
    yield "termination", box(0,6.45,5.04,12,3.5,.26).val()
    yield "red", box(0,6.4,2.30,11.4,3.6,2.74).edges("|Z").fillet(.16).val()
    yield "red", box(0,-2.45,2.83,11.28,14.1,.44).edges("|Z").fillet(.18).val()
    for s in (-1,1):
        yield "termination", box(5.85*s,6.45,2.3,.30,3.5,2.74).val()
        yield "termination", box(5.85*s,7.575,0,.30,1.25,2.30).edges("|X and <Z").fillet(.36).val()
    for x in (-3.5,-1,1,3.5):
        yield "termination", box(x,9.,2.30,.60,1.60,.23).edges("|Z and >Y").fillet(.27).val()
        for z in (2.72,3.27):
            yield "silver", box(x,-2.1,z,.74,13.4,.11).edges("|Z").fillet(.17).val()
