"""VCNL4020 document 83476 drawing 6.550-5319. Top view with emitter left."""
PART = "electronic_ic_sensor_proximity_ambient_light_vdfn_10_vishay_vcnl4020_gs08"
PACKAGE = "vcnl4020_gs08"
PAGE = 14
BOUNDS = [4.9, 2.4, .83]
MARKING = dict(policy="verified_literal", text="VCNL42", physical_aspect=True,
               maximum_width_mm=1.78, maximum_height_mm=.32, offset_x_mm=-.39, offset_y_mm=-.84,
               photograph_url="https://cdn-shop.adafruit.com/970x728/5810-04.jpg")
INK = ("plastic", [.29, .28, .28], .57)
MATERIALS = {
    "coating": ("plastic", [.014, .013, .016], .38),
    "filter": ("lens", [.009, .006, .012], .18),
    "sensor": ("metal", [.036, .114, .123], .17),
    "termination": ("metal", [.68, .64, .54], .36),
    "edge": ("metal", [.72, .35, .109], .34),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    lid = box(0,0,.018,4.9,2.4,.812).edges("|Z").fillet(.035)
    for x, y, w, d in [(-1.76,.07,1.04,1.65),(-.42,.30,.76,1.04),(1.70,.30,1.06,1.31)]:
        window = box(x,y,.797,w,d,.06).edges("|Z").fillet(.16)
        lid = lid.cut(window)
        yield "filter", box(x,y,.797,w-.01,d-.01,.029).edges("|Z").fillet(.16).val()
    yield "coating", lid.val()
    yield "sensor", box(-.42,.30,.826,.54,.42,.001).val()
    for i in range(5):
        x = -1.80+.685*i
        yield "edge", box(x,-1.195,.018,.30,.01,.13).val()
        yield "termination", box(x,-.925,0,.30,.55,.018).val()
    for x,w,pad,depth in [(-1.67,.73,1.08,1.07),(-.18,.95,1.31,1.45),(1.44,.98,1.31,1.45)]:
        lead = box(x,1.08,0,w,.24,.018).union(box(x,.96-depth/2,0,pad,depth,.018))
        if x != -.18:
            lead = lead.cut(cq.Workplane("XY",origin=(x,1.2,-.01)).circle(.18).extrude(.06))
        yield "termination", lead.val()
