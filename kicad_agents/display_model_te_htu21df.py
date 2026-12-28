"""TE HTU21DF, May 2017 pp. 17–19. Membrane right, pin 1 lower left."""
PART = "electronic_ic_sensor_humidity_temperature_dfn_6_te_connectivity_hpp845e131r1"
PACKAGE = "te_htu21df"
BOUNDS = [3, 3, 1.13]
PAGE = 19
MARKING = dict(policy="verified_literal", text="HTU21\nD", physical_aspect=True,
               rotation_degrees=270, maximum_width_mm=1.45, maximum_height_mm=.74,
               offset_x_mm=-.94)
INK = ("plastic", [.58, .55, .51], .48)
MATERIALS = {
    "coating": ("plastic", [.056, .054, .052], .47),
    "termination": ("metal", [.81, .64, .30], .31),
    "membrane": ("plastic", [.85, .84, .80], .62),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    body = box(0, 0, .02, 3, 3, .88).edges("|Z").fillet(.026)
    for x in (-1, 0, 1):
        for y in (-1.31, 1.31):
            terminal = box(x, y, 0, .4, .38, .18).edges("|Z").fillet(.03)
            yield "termination", terminal.val()
            body = body.cut(terminal)
    ep = (cq.Workplane("XY").polyline([(-1.2, -.35), (-.8, -.75), (1.2, -.75),
                                       (1.2, .75), (-1.2, .75)]).close().extrude(.02))
    yield "termination", ep.val()
    yield "coating", body.val()
    yield "membrane", box(.55, 0, .9, 1.9, 2.5, .23).edges("|Z").fillet(.43).edges(">Z").fillet(.037).val()
