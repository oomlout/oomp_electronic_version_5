"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_connector_dc_power_jack_through_hole_right_angle_sofng_dc_002_t13"
PACKAGE = "dc_002_t13"
BOUNDS = [11.2, 5.45, 10.4]
PAGE = 1
MATERIALS = {
    'ceramic': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    def axial(x, r, length):
        return cq.Workplane("YZ", origin=(x, 0, 4.5)).circle(r).extrude(length)

    shell = box(0,0,0,11.2,5,6.1).union(box(-1.84,0,6.1,7.52,5,.94))
    shell = shell.union(box(-4.82,0,6,1.56,5,1.2)).edges('|X').fillet(.09)
    yield "ceramic", shell.cut(axial(-5.7,2.15,8.6)).val()
    yield "termination", axial(-4.49,.65,7.63).edges("<X").fillet(.55).val()
    tip = [(-5,2.34),(-3,2.81),(-1,2.58),(1,2.3),(1,2.09),(-1,2.36),(-3,2.58),(-5,2.12)]
    yield "termination", cq.Workplane("XZ", origin=(0,.45,0)).polyline(tip).close().extrude(.9).val()
    for x in (.7,5.2):
        yield "termination", box(x,0,-3.2,.3,1,3.6).edges("|X and <Z").fillet(.46).val()
    yield "termination", box(2.9,-2.8,-3.2,1,.3,6).edges("|Y and <Z").fillet(.46).val()
    yield "termination", box(2.9,-2.6,2.69,1,.7,.3).val()

STUDIO_TURN = True
