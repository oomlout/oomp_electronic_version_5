"""ECC R0902N vertical D1, p2 and p4. Board at Z=3.8, terminals forward."""
PART = "electronic_potentiometer_rotary_9_mm_10000_ohm_linear_vertical_electronics_china_r0902n_dd1_b10k_gp"
PACKAGE = "r0902n_dd1"
PAGE = 4
BOUNDS = [9.8, 12.75, 33.8]
MATERIALS = {
    "carrier": ("plastic", [.019, .087, .235], .36),
    "coating": ("metal", [.65, .64, .60], .29),
    "termination": ("metal", [.74, .73, .7], .34),
    "shaft": ("plastic", [.018, .018, .023], .38),
}


def solids():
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
    yield "coating", disk(0,0,10.6,3.52,1.42).edges(">Z").fillet(.18).val()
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
        yield "termination", box(x,-7,.7,.62,.50,3.52).edges("<Z").chamfer(.11).val()
    yield "shaft", disk(0, 0, 12.02, 3.18, 1.58).val()
    stem = disk(0, 0, 13.6, 3, 20.2).edges(">Z").chamfer(.36)
    cut = box(0, -3, 21.8, 8, 3, 13).rotate((0, 0, 0), (0, 0, 1), -40)
    yield "shaft", stem.cut(cut).val()
