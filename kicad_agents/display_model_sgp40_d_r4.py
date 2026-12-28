"""Sensirion SGP40-D-R4 nominal display model. +Y is up in the marking diagram."""
PART = "electronic_ic_sensor_gas_voc_dfn_6_sensirion_sgp40_d_r4"
PACKAGE = "sgp40_d_r4"
BOUNDS = [2.44, 2.44, 0.85]
PAGE = 15
MARKING = dict(policy="verified_literal", text="SGP40", physical_aspect=True,
               maximum_width_mm=1.42, maximum_height_mm=.48,
               text_regions_mm=[["SGP40",0,0.85,1.38,0.33]])
INK = ("plastic", [.69, .68, .62], .43)
MATERIALS = {
    "coating": ("plastic", [.038, .036, .037], .47),
    "termination": ("metal", [.77, .74, .68], .32),
    "port": ("plastic", [.77, .73, .63], .58),
    "pin_indicator": INK,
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
    ep = box(0, 0, 0, 1.25, 1.64, .02).edges("|Z and <X and >Y").chamfer(.30)
    yield "termination", ep.val()
    port = cq.Workplane("XY", origin=(.32, -.32, h-.12)).circle(0.4).extrude(.12)
    dot = cq.Workplane("XY", origin=(-.92, .87, h-.01)).circle(.118).extrude(.01)
    body = body.cut(dot)
    yield "pin_indicator", dot.val()
    yield "coating", body.cut(port).val()
    yield "port", port.intersect(box(0, 0, h-.12, w, d, .078)).val()
