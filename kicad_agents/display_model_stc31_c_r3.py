"""Sensirion STC31-C-R3 nominal display model. +Y is up in the marking diagram."""
PART = "electronic_ic_sensor_gas_concentration_qfn_12_sensirion_stc31_c_r3"
PACKAGE = "stc31_c_r3"
BOUNDS = [3, 3.5, 1]
PAGE = 21
MARKING = dict(policy="verified_literal", text="STC31\nC", physical_aspect=True,
               maximum_width_mm=1.92, maximum_height_mm=.48,
               text_regions_mm=[["STC31",0,-0.65,1.87,0.46],["C",-0.84,-1.26,0.38,0.43]])
INK = ("plastic", [.012, .015, .017], .43)
MATERIALS = {
    "coating": ("metal", [.64, .62, .56], .46),
    "termination": ("metal", [.77, .74, .68], .32),
    "port": ("plastic", [.009, .008, .01], .58),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w, d, h = BOUNDS
    body = box(0, 0, .02, w, d, h-.02).edges("|Z").fillet(.032).edges(">Z").fillet(.022)
    for u in (-.8, 0, .8):
        for sign in (-1, 1):
            land = box(sign*(w-.35)/2, u, 0, .35, 0.3, .15).edges("|Z").fillet(.025)
            body = body.cut(land)
            yield "termination", land.val()
            land = box(u, sign*(d-.35)/2, 0, .30, .35, .15).edges("|Z").fillet(.025)
            body = body.cut(land)
            yield "termination", land.val()
    ep = box(0, 0, 0, 1.8, 2.3, .02).edges("|Z and <X and >Y").chamfer(.30)
    yield "termination", ep.val()
    port = cq.Workplane("XY", origin=(-.69, .51, h-.12)).circle(0.4).extrude(.12)
    yield "coating", body.cut(port).val()
    yield "port", port.intersect(box(0, 0, h-.12, w, d, .078)).val()
