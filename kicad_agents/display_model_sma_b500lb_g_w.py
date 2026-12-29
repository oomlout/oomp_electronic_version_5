"""AOP SMA-B500LB G/W Rev A p. 3, face up with pin 1 at lower left."""
PART = "electronic_display_led_bar_graph_5_segment_blue_common_anode_american_opto_plus_sma_b500lb_g_w"
PACKAGE = "sma_b500lb_g_w"
BOUNDS = [20.20, 16.90, 3.10]
PAGE = 3
MATERIALS = {"pcb": ("plastic", [.033, .027, .032], .49),
             "reflector": ("plastic", [.93, .92, .88], .45),
             "mask": ("plastic", [.38, .43, .43], .47),
             "diffuser": ("plastic", [.86, .87, .84], .38),
             "termination": ("metal", [.80, .70, .45], .28)}


def solids():
    import cadquery as cq

    def sheet(w, h, z, t):
        return (cq.Workplane("XY", origin=(0, 0, z)).moveTo(-w/2, -h/2+2.10)
                .radiusArc((-w/2+2.10, -h/2), 2.10)
                .lineTo(w/2, -h/2).lineTo(w/2, h/2).lineTo(-w/2, h/2).close().extrude(t))

    board = sheet(20.2, 16.9, .06, 1.54)
    for x in (-5.08, 0, 5.08):
        for side in (-1, 1):
            edge = side * 8.45
            groove = cq.Workplane("XY", origin=(x, edge, -.1)).circle(.70).extrude(1.85)
            land = cq.Workplane("XY", origin=(x, side*7.85, .8)).box(2.4, 1.20, 1.60)
            board = board.cut(land)
            yield "termination", land.cut(groove).val()
    yield "pcb", board.val()
    yield "reflector", sheet(20.2, 14.5, 1.60, 1.41).val()
    face = sheet(20.2, 14.5, 3.01, .09)
    for x in (-8.1, -4.05, 0, 4.05, 8.1):
        bar = cq.Workplane("XY", origin=(x, 0, 3.01)).rect(2.4, 11.50).extrude(.08)
        face = face.cut(bar.faces(">Z").wires().toPending().extrude(.04))
        yield "diffuser", bar.val()
    yield "mask", face.val()
