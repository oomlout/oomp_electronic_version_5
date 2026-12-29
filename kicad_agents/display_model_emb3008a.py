"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_speaker_through_hole_30_mm_8_ohm_sanco_emb_3008a"
PACKAGE = "emb3008a"
BOUNDS = [29.7, 29.7, 15.7]
PAGE = 1
MATERIALS = {
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'rear': ('plastic', [0.78, 0.52, 0.19], 0.43),
    'white': ('plastic', [0.92, 0.91, 0.9], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'cone': ('metal', [0.19, 0.174, 0.16], 0.42),
    'coil': ('metal', [0.69, 0.24, 0.08], 0.28),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    import math
    for x in (-7.5, 7.5):
        yield "termination", disc(x, 0, 0, .5, 3.4).edges("<Z").chamfer(.05).val()
        yield "white", box(x, -4, 3.32, 2.65, .5, .08).val()
    for y in (-4.75, -3.25):
        yield "white", box(-7.5, y, 3.32, .5, 1, .08).val()
    yield "rear", disc(0, 0, 3.4, 14.28, .55).val()
    # Rotate lower rim seam so both outer diameter extrema survive tessellation.
    rim = cq.Workplane("XY", origin=(0, 0, 3)).circle(14.85).circle(14.3).extrude(.4)
    yield "coating", rim.rotate((0, 0, 0), (0, 0, 1), 90).val()
    shell = disc(0, 0, 3.4, 14.85, 12.3).edges(">Z").fillet(.55)
    shell = shell.cut(disc(0, 0, 2.9, 14.3, 1.05)).cut(disc(0, 0, 15.1, 12.95, .8))
    shell = shell.cut(disc(0, 0, 12.5, 12.6, 1.7))
    holes = [(0, 0)]
    for count, r, offset in ((6, 4.2, 0), (12, 8.3, .5)):
        for i in range(count):
            a = (i + offset) * math.tau / count
            holes.append((r*math.cos(a), r*math.sin(a)))
    cutter = cq.Workplane("XY", origin=(0, 0, 14)).pushPoints(holes).circle(1.37).extrude(2)
    yield "coating", shell.cut(cutter).val()
    yield "cone", disc(0, 0, 12.5, 12.55, .35).val()
    yield "coil", cq.Workplane("XY", origin=(0, 0, 12.85)).circle(6.4).circle(6).extrude(.1).val()
