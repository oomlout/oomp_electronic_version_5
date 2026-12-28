"""Vishay 84286 p. 8. Top view with an optical cutaway to expose the sensor."""
PART = "electronic_ic_sensor_ambient_light_smd_4_vishay_veml7700_tt"
PACKAGE = "veml7700_tt"
BOUNDS = [6.6, 3.0, 2.35]
PAGE = 8
MATERIALS = {
    "resin": ("lens", [.65, .63, .59], .17),
    "termination": ("metal", [.71, .68, .65], .26),
    "sensor": ("metal", [.21, .15, .33], .22),
    "wire": ("metal", [.90, .61, .17], .26),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    resin = box(0, 0, .30, 6.6, 3, 2.05).edges().chamfer(.12)
    resin = resin.cut(box(0, .22, 1.17, 5.84, 2.09, 1.55).edges("|Z").fillet(.21))
    for i in range(4):
        x = (i-1.5)*1.27
        lead = box(x, -.96, 0, .50, 1.08, .17)
        lead = lead.union(box(x, -1.39, .17, .50, .17, 1.18))
        lead = lead.union(box(x, -1.075, 1.18, .50, .64, .17))
        lead = lead.union(box(x, .14, 1.18, .80 if i!=2 else 1.38, 1.8, .17))
        resin = resin.cut(lead)
        yield "termination", lead.val()
    yield "resin", resin.val()
    yield "sensor", box(.15, .45, 1.35, 1.01, .98, .14).edges("|Z").fillet(.025).val()
    for x, u in ((-1.905, -.29), (-.635, -.22), (1.905, .54)):
        y = .56 if x != -.635 else .14
        path = cq.Workplane("XZ", origin=(0, y, 0)).moveTo(x, 1.35).threePointArc(((x+u)/2, 1.69), (u, 1.49))
        yield "wire", cq.Workplane("XY", origin=(x, y, 1.35)).circle(.012).sweep(path).val()
