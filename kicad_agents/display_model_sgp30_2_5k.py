"""Sensirion SGP30-2.5k nominal display model. +Y is up in the marking diagram."""
PART = "electronic_ic_sensor_gas_voc_dfn_6_sensirion_sgp30_2_5k"
PACKAGE = "sgp30_2_5k"
BOUNDS = [2.45, 2.45, 0.9]
PAGE = 13
MARKING = dict(policy="verified_literal", text="SGP30", physical_aspect=True,
               maximum_width_mm=1.42, maximum_height_mm=.48,
               text_regions_mm=[["S",-0.989,0.99,0.21,0.24],["GP",0.91,0.99,0.42,0.24],["3",-0.989,-0.74,0.21,0.24],["0",0.86,-0.74,0.21,0.24]])
INK = ("plastic", [.69, .68, .62], .43)
MATERIALS = {
    "coating": ("plastic", [.038, .036, .037], .47),
    "termination": ("metal", [.77, .74, .68], .32),
    "port": ("plastic", [.77, .73, .63], .58),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    w, d, h = BOUNDS
    body = box(0, 0, .02, w, d, h-.02).edges("|Z").fillet(.032).edges(">Z").fillet(.022)
    for u in (-.8, 0, .8):
        for sign in (-1, 1):
            land = box(sign*(w-.35)/2, u, 0, .35, 0.4, .15).edges("|Z").fillet(.025)
            body = body.cut(land)
            yield "termination", land.val()
    ep = box(0, 0, 0, 1.25, 1.7, .02).edges("|Z and <X and >Y").chamfer(.30)
    yield "termination", ep.val()
    port = cq.Workplane("XY", origin=(0, 0, h-.12)).circle(0.8).extrude(.12)
    key = box(0, .84, h-.12, .21, .28, .12).rotate((0, 0, 0), (0, 0, 1), 45)
    port = port.union(key)
    yield "coating", body.cut(port).val()
    yield "port", port.intersect(box(0, 0, h-.12, w, d, .078)).val()
