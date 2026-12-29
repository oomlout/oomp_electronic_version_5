"""Vishay 83647 p. 6, dual tall SOIC-8 in KiCad top orientation."""
PART = "electronic_ic_optocoupler_dual_phototransistor_soic_8_vishay_ild213t"
PACKAGE = "ild213t_soic8"
PAGE = 6
BOUNDS = [6.1, 5.84, 3.32]
MARKING = dict(policy="verified_literal", text="D213", maximum_width_mm=1.95,
               maximum_height_mm=.61, rotation_degrees=270, offset_x_mm=.55)
INK = ("plastic", [.52, .47, .42], .50)
MATERIALS = {"coating": ("plastic", [.021, .019, .022], .44),
             "termination": ("metal", [.72, .70, .69], .30)}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .15)).rect(3.57, 5.49)
            .workplane(offset=1.40).rect(3.91, 5.84)
            .workplane(offset=.20).rect(3.91, 5.84)
            .workplane(offset=1.57).rect(3.55, 5.48).loft(ruled=True))
    bevel = (cq.Workplane("XZ", origin=(0, 3, 0))
             .polyline([(-2, 2.71), (-2, 3.5), (-1.21, 3.5)]).close().extrude(6))
    index = cq.Workplane("XY", origin=(-.97, 2.04, 3.27)).circle(.24).extrude(.12)
    yield "coating", body.cut(bevel).cut(index).edges("%Circle").fillet(.015).val()
    profile = [(1.92, 1.75), (2.42, 1.75), (2.71, .20), (3.05, .20),
               (3.05, 0), (2.54, 0), (2.25, 1.55), (1.92, 1.55)]
    for y in (1.905, .635, -.635, -1.905):
        for side in (-1, 1):
            outline = [(side*x, z) for x, z in profile]
            lead = cq.Workplane("XZ", origin=(0, y+.205, 0)).polyline(outline).close().extrude(.41)
            yield "termination", lead.edges("|Y").fillet(.075).val()
