"""Vishay VCNL4030X01. Drawing 6.550-5326.01-4, top view."""
PART = "electronic_ic_sensor_proximity_ambient_light_qfn_8_vishay_vcnl4030x01_gs08"
PACKAGE = "vcnl4030x01_gs08"
PAGE = 17
BOUNDS = [4., 2.36, .75]
MATERIALS = {
    "coating": ("plastic", [.014, .013, .016], .45),
    "filter": ("lens", [.011, .009, .014], .18),
    "die": ("metal", [.072, .099, .127], .25),
    "termination": ("metal", [.72, .65, .53], .36),
    "anode": ("metal", [.72, .37, .10], .27),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    body = box(0,0,.016,4.,2.36,.734).edges("|Z").fillet(.02)
    for x,y,w,h in [(-1.25,-.22,.78,1.18),(1.16,.04,.80,.78)]:
        body = body.cut(box(x,y,.697,w,h,.07).edges("|Z").fillet(.15))
        yield "filter", box(x,y,.697,w-.008,h-.008,.042).edges("|Z").fillet(.15).val()
        yield "die", box(x,y,.739,.36,.39,.003).val()
    yield "coating", body.val()
    yield "anode", box(-1.25,-.22,.742,.15,.14,.002).val()
    yield "termination", box(.49,0,0,1.95,1.03,.016).val()
    for sign in (-1,1):
        for i in range(4):
            x = -1.575 + i*1.05
            depth = (.77 if sign > 0 else .70) if i == 0 else .40
            land = box(x,sign*(1.18-depth/2),0,.65,depth,.016)
            if i == 0 and sign > 0:
                land = land.union(box(-1.275,.26,0,.91,.62,.016))
            yield "termination", land.val()
            yield "termination", box(x,sign*1.177,.016,.65,.006,.134).val()
