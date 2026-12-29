"""Alps Alpine 722, 731 and RK09K Drawing 3. Full counterclockwise, terminals forward."""
PART = "electronic_potentiometer_rotary_9_mm_10000_ohm_linear_vertical_alps_alpine_rk09k1130d62"
PACKAGE = "rk09k1130d62"
PAGE = 3
BOUNDS = [9.8, 12.75, 23.8]
MATERIALS = {
    "carrier": ("plastic", [.029, .027, .036], .44),
    "coating": ("metal", [.65, .64, .60], .33),
    "termination": ("metal", [.74, .73, .7], .34),
    "shaft": ("lens", [.71, .72, .73], .39),
    "pointer": ("plastic", [.91, .91, .88], .39),
}


def solids():
    import math
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w, d, h, centered=(True,True,False))

    def disk(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x,y,z)).circle(r).extrude(h)

    base = box(0, 0, 5.48, 9.24, 11, 4.82).edges("|Z").fillet(1.58)
    yield "carrier", base.cut(box(0,-5.24,8.15,3.8,2,2.5)).val()
    yield "carrier", box(0,-5.45,5.57,7,.96,1.92).val()
    cover = box(0, 0, 10.3, 9.8, 10.72, .3).edges("|Z").fillet(1.85)
    yield "coating", cover.edges(">Z").fillet(.13).val()
    yield "coating", disk(0,0,10.6,3.52,.8).edges(">Z").fillet(.18).val()
    for s in (-1,1):
        for y in (-3.95,3.95):
            yield "carrier", disk(3.06*s,y,10.6,.75,.54).edges(">Z").fillet(.23).val()
            yield "carrier", disk(3.06*s,y,4.86,.66,.62).val()
        yield "coating", box(4.76*s,0,5.16,.28,7.02,5.2).val()
        yield "coating", box(4.76*s,0,3.8,.28,6,1.36).val()
        spring = [(4.62,3.8),(4.62,2.61),(3.85,1.91),(3.85,1.32),(4.48,0), (4.64,0),
                  (4.74,.12),(4.13,1.4),(4.13,1.8),(4.9,2.48),(4.9,3.8)]
        tab = cq.Workplane("XZ",origin=(0,1,0)).polyline([(s*x,z) for x,z in spring])
        yield "coating", tab.close().extrude(2.).edges("|Y").fillet(.07).val()
    for x in (-2.5,0.,2.5):
        bend = (cq.Workplane("YZ",origin=(x-.66,0,0)).moveTo(-5.93,7.39)
                .lineTo(-6.55,7.39).radiusArc((-7.25,6.69),-.70).lineTo(-7.25,4.22)
                .lineTo(-6.75,4.22).lineTo(-6.75,6.69).radiusArc((-6.55,6.89),.2)
                .lineTo(-5.93,6.89).close().extrude(1.32))
        yield "termination", bend.val()
        yield "termination", box(x,-7,.6,.62,.50,3.62).edges("<Z").chamfer(.11).val()
    yield "shaft", disk(0,0,11.4,3.,5.4).val()
    points = []
    for i in range(80):
        theta = math.pi*i/40
        r = 2.85 if i%2 else 3.
        points.append((r*math.cos(theta), r*math.sin(theta)))
    grip = cq.Workplane("XY",origin=(0,0,16.8)).polyline(points).close().extrude(6.7)
    yield "shaft", grip.val()
    end = cq.Workplane("XY", origin=(0,0,23.5)).circle(2.85).workplane(offset=.3).circle(2.7).loft()
    stripe = box(0,-2.13,23.72,.34,1.45,.08).rotate((0,0,0),(0,0,1),-40)
    yield "shaft", end.cut(stripe).val()
    yield "pointer", stripe.val()
