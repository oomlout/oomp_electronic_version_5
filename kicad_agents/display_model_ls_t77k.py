"""LS T77K, light-emitting side up for display. OSRAM p.10."""
PART = "electronic_led_plcc_2_red_reverse_mount_osram_ls_t77k_j1l2_1_0_2_r18_z"
PACKAGE = "ls_t77k"
PAGE = 10
BOUNDS = [5.2, 2.8, 1.9]
MATERIALS = {"ceramic": ("plastic", [.88, .87, .82], .34),
             "termination": ("metal", [.68, .67, .70], .26),
             "reflector": ("metal", [.49, .49, .50], .20),
             "die": ("plastic", [.075, .016, .012], .23),
             "bond": ("metal", [.90, .61, .22], .22)}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY").rect(3.04, 2.64).workplane(offset=.91).rect(3.2, 2.8)
    body = body.workplane(offset=.92).rect(3.04, 2.64).loft(ruled=True)
    body = body.edges().fillet(.055)
    cup = cq.Workplane("XY", origin=(0, 0, .91)).circle(.82).workplane(offset=.92).circle(1.2).loft()
    cut = cq.Workplane("XY", origin=(0, 0, 1.36)).polyline([(-2, .20), (-.20, 2), (-2, 2)]).close().extrude(.55)
    yield "ceramic", body.cut(cup).cut(cut).val()
    inner = cq.Workplane("XY", origin=(0, 0, .96)).circle(.79).workplane(offset=.88).circle(1.18).loft()
    yield "reflector", cup.cut(inner).val()
    yield "die", cq.Workplane("XY", origin=(0, 0, 1.03)).box(.32, .32, .14).val()
    wire = cq.Workplane("XZ").moveTo(0, 1.1).threePointArc((.37, 1.31), (.70, .96))
    yield "bond", cq.Workplane("XY", origin=(0, 0, 1.10)).circle(.014).sweep(wire).val()
    for sign in (-1, 1):
        path = [(1.56, .90), (2.13, .90), (2.26, 1.76), (2.60, 1.76),
                (2.60, 1.90), (2.14, 1.90), (2.01, 1.04), (1.56, 1.04)]
        lead = (cq.Workplane("XZ", origin=(0, 1.10, 0)).polyline([(sign*x, z) for x, z in path])
                .close().extrude(2.2).edges("|Y").fillet(.06))
        yield "termination", lead.val()