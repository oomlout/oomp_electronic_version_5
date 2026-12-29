"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_switch_slide_surface_mount_sp3t_rongli_msk_13c01"
PACKAGE = "msk_13c01"
BOUNDS = [10.8, 5.4, 2.7]
PAGE = 1
MATERIALS = {
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    yield 'coating', box(0,0,.8,9.3,2.8,1.7).edges('|Z').fillet(.15).val()
    yield 'termination', box(0,0,2.5,9.7,2.8,.2).edges('|Z').fillet(.2).val()
    yield 'coating', box(0,-2,1.1,1.3,1.8,1).edges('|Z').fillet(.09).val()
    for x in (-3,-1.5,1.5,3):
        yield 'termination', box(x,1.92,.7,.4,1.16,.2).val()
    for s in (-1,1):
        yield 'coating', disc(2.5*s,0,0,.35,.9).edges('<Z').chamfer(.06).val()
        yield 'termination', box(4.75*s,0,.7,.2,2.24,1.92).val()
        for y in (-.99,.99):
            yield 'termination', box(5.03*s,y,.7,.74,.4,.2).val()

MPN = "MSK-13C01"
REVIEWED_FOOTPRINT = "OOMP_Custom:" + PART
ONLINE_DRAWING = "https://www.cnrle.com/assets/switches/mini-64-5-detail.webp"
