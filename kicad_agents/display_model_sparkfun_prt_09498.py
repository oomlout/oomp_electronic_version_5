"""PRT-09498. 4UCON 07821 A0. Mating face -Y, pin 1 right from front.

Pegs per drawing. SparkFun photos appear pegless. Cavities are schematic.
"""
PART = "electronic_connector_atx_4_2_mm_24_pin_through_hole_right_angle_sparkfun_prt_09498"
PACKAGE = "sparkfun_prt_09498"
BOUNDS = [51.8, 20., 14.8]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.805, .782, .689], .33),
    "termination": ("metal", [.66, .64, .61], .26),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # PCB top z=0. Face y=0. Dimensions of latch, peg barb and keys approximate.
    shell = box(0, 6.3, 0, 51.8, 12.6, 10).edges("|Y").fillet(.29)
    latch = [(0, 10), (3, 11.3), (3.8, 11.3), (3.8, 10)]
    yield "ceramic", cq.Workplane("YZ", origin=(-1.7, 0, 0)).polyline(latch).close().extrude(3.4).val()
    for x in (-23.1, 23.1):
        peg = cq.Workplane("XY", origin=(x, 6.6, -3.1)).circle(1.44).extrude(3.1)
        peg = peg.union(cq.Workplane("XY", origin=(x, 6.6, -3.1)).circle(1.59).extrude(.91).edges("<Z").chamfer(.54))
        for solid in peg.cut(box(x, 6.6, -3.2, .63, 4, 3.1)).solids().vals():
            yield "ceramic", solid
    # Two tail rows. Outside bend radius 1.22, lead section 1.20 square.
    cuts = []
    for i in range(12):
        x = (i-5.5)*4.2
        for row, (z, y) in enumerate(((2.9, 13.9), (7.1, 19.4))):
            k = .8 if ((i % 4 in (1, 2)) ^ bool(row)) else .02
            cut = [(-1.85, 1.85), (1.85, 1.85), (1.85, -1.85+k),
                   (1.85-k, -1.85), (k-1.85, -1.85), (-1.85, -1.85+k)]
            cuts.append(cq.Workplane("XZ", origin=(x, 10.4, z)).polyline(cut).close().extrude(10.5).val())
            bend = (cq.Workplane("YZ", origin=(x-.6, 0, 0))
                    .moveTo(2, z+.6).lineTo(y-.62, z+.6)
                    .radiusArc((y+.6, z-.62), 1.22).lineTo(y+.6, -3.5)
                    .lineTo(y-.6, -3.5).lineTo(y-.6, z-.62)
                    .radiusArc((y-.62, z-.6), -.02).lineTo(2, z-.6).close()
                    .extrude(1.2).edges("<Z").chamfer(.26).edges("<Y").chamfer(.27))
            yield "termination", bend.val()
    yield "ceramic", shell.val().cut(*cuts)
