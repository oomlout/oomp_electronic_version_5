"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_ic_sensor_infrared_receiver_smd_3_everlight_irm_v538t_tr1"
PACKAGE = "irm_v538t"
BOUNDS = [5.3, 3.8, 2.65]
PAGE = 7
MATERIALS = {
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'lens': ('plastic', [0.014, 0.022, 0.032], 0.1),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    yield "coating", box(0,-.7,.1,5.08,2.4,2.43).edges("|Z").fillet(.09).val()
    lens = cq.Workplane("XY", origin=(-.63,.381,1.1)).sphere(1.52)
    yield "lens", lens.intersect(box(-.63,1.18,.02,3.2,1.53,2.45)).val()
    yield "termination", box(0,-.7,2.53,5.3,2.4,.12).val()
    for x in [-2.595,2.595]:
        yield "termination", box(x,-.7,.8,.11,2.4,1.73).val()
    yield "termination", box(1.68,.55,.13,1.1,.1,2.46).val()
    yield "termination", box(1.68,1.025,0,1.1,1.05,.13).val()
    for x in (-1.7,0,1.7):
        yield "termination", box(x,-1.6,0,.60,.6,.19).val()
