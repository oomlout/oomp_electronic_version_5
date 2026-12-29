"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_crystal_6715_surface_mount_4_pin_32_768_khz_7_pf_65000_ohm_esr_epson_q13mc14620001"
PACKAGE = "mc146_7pf"
BOUNDS = [6.9, 1.5, 1.4]
PAGE = 1
MARKING = {'policy': 'verified_literal', 'text': 'EA', 'physical_aspect': True, 'maximum_width_mm': 1.14, 'maximum_height_mm': 0.59}
INK = ('plastic', [0.86, 0.833, 0.749], 0.4)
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

    side = [(-3.35,.15),(3.35,.15),(3.29,1.4),(-2.82,1.4),(-3.33,.86)]
    body = cq.Workplane('XZ',origin=(0,.75,0)).polyline(side).close().extrude(1.5)
    for x in (-2.27,2.55):
        body = body.cut(disc(x,0,1.36,.37,.18))
    yield 'coating', body.edges().fillet(.018).val()
    for s in (-1,1):
        for y in (-.425,.425):
            yield 'termination', box(3.25*s,y,0,.4,.3,.16).union(box(3.395*s,y,.1,.11,.3,.23)).val()
    yield 'termination', box(3.4,0,.16,.09,1.04,.14).val()
