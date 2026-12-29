"""Yageo CFR-12J, pages 3 and 14. All four bands are physical surfaces."""
PART = "electronic_resistor_sixth_watt_through_hole_330_ohm_yageo_cfr_12jt_52_330r"
PACKAGE = "cfr_12jt"
BOUNDS = [5.53, 1.9, 4.9]
PAGE = 14
MATERIALS = {"body": ("plastic", [.65, .42, .22], .46),
             "orange": ("plastic", [.98, .18, .012], .39),
             "brown": ("plastic", [.155, .035, .009], .42),
             "gold": ("metal", [.83, .54, .16], .37),
             "termination": ("metal", [.72, .70, .67], .29)}


def solids():
    import cadquery as cq

    profile = [(-1.7, 0), (-1.7, .69), (-1.58, .88), (-1.44, .95), (-1., .95),
               (-.79, .84), (.79, .84), (1., .95), (1.44, .95), (1.58, .88),
               (1.7, .69), (1.7, 0)]
    # Split the turned surface into colour regions without coplanar overpainting.
    body = (cq.Workplane("XY").polyline(profile).close().revolve(360, (0, 0), (1, 0))
            .edges("%Circle").fillet(.068).translate((0, 0, .95)))
    for x, colour in [(-1.21, "orange"), (-.55, "orange"), (.11, "brown"), (1.21, "gold")]:
        band = cq.Workplane("XY", origin=(x, 0, .95)).box(.247, 2.1, 2.1)
        yield colour, body.intersect(band).val()
        body = body.cut(band)
    for solid in body.solids().vals():
        yield "body", solid
    path = (cq.Workplane("XZ").moveTo(1.7, .95).lineTo(2.09, .95)
            .radiusArc((2.54, .50), .45).lineTo(2.54, -3.))
    wire = cq.Workplane("YZ", origin=(1.70, 0., .95)).circle(.225).sweep(path)
    yield "termination", wire.val()
    yield "termination", wire.mirror("YZ").val()
