"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_potentiometer_slide_60_mm_10000_ohm_adafruit_4219"
PACKAGE = "adafruit_4219"
BOUNDS = [75, 9.5, 26.2]
PAGE = 1
MATERIALS = {
    'track': ('plastic', [0.31, 0.086, 0.026], 0.47),
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'pointer': ('plastic', [0.92, 0.91, 0.9], 0.39),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    yield 'track', box(0,0,3.4,74.8,8.6,1.28).val()
    shell = box(0,0,4.68,75,9.5,5.1).edges('>Z').fillet(.54)
    for s in (-1,1):
        shell = shell.cut(disc(35.5*s,0,6,1,4))
        for x,y in ((31.4,-4.25),(32.6,4.25)):
            yield 'termination', box(s*x,y,.36,1.22,.4,4.88).edges('|Y and <Z').fillet(.54).val()
    yield 'termination', shell.cut(box(0,0,7,65,3,4)).val()
    yield 'coating', box(0,0,9.55,68.4,8.3,.35).cut(box(0,0,9.4,64,.31,1)).val()
    for x,y in ((-36.75,-1.75),(-36.75,1.75),(36.75,-1.75)):
        yield 'termination', box(x,y,0,.4,.82,3.5).edges('<Z').chamfer(.11).val()
    yield 'termination', box(0,0,8,4,1.15,8.9).val()
    section = [(-5.6,16.9),(5.6,16.9),(4.3,23.8),(0,26.1),(-4.3,23.8)]
    yield 'coating', cq.Workplane('XZ',origin=(0,3.5,0)).polyline(section).close().extrude(7).edges().fillet(.42).val()
    yield 'pointer', box(0,0,16.94,.86,7.15,9.26).edges('|Y and >Z').fillet(.4).val()
