"""Vishay 84274 Fig. 14 rotated CCW. Standard VCNL4040 without interposer."""
PART = "electronic_ic_sensor_proximity_ambient_light_smd_8_vishay_vcnl4040m3oe"
PACKAGE = "vcnl4040m3oe"
PAGE = 14
BOUNDS = [4., 2., 1.1]
MATERIALS = {
    "coating": ("plastic", [.015, .013, .015], .43),
    "base": ("plastic", [.032, .024, .027], .50),
    "die": ("metal", [.084, .065, .084], .22),
    "emitter": ("metal", [.35, .233, .130], .33),
    "termination": ("metal", [.87, .52, .16], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    def disc(x, z, radius, h):
        return cq.Workplane("XY", origin=(x,0,z)).circle(radius).extrude(h)

    yield "base", box(0,0,.018,4,2,.35).edges("|Z").fillet(.02).val()
    cap = box(0,0,.368,4,2,.732).edges("|Z").fillet(.02)
    sensor = disc(1.45,.96,.55,.16).cut(box(2.37,0,.95,1,2,.19))
    yield "coating", cap.cut(disc(-1.15,.72,.60,.4)).cut(sensor).val()
    yield "emitter", disc(-1.15,.72,.39,.007).val()
    yield "die", box(1.40,0,.96,.62,.73,.012).val()
    for y in (-.13,.10):
        yield "termination", box(1.41,y,.972,.60,.018,.004).val()
    for i in range(4):
        for side in (-1,1):
            land = box((i-1.5)*1.075,side*.70,0,.675,.50,.018)
            if i < 2:
                land = land.cut(disc(-1.15,-.01,.55,.04))
            yield "termination", land.val()
