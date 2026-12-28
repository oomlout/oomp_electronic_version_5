"""Avago AV02-1054EN p. 4. Tall, narrow SO-8. Pin one at negative X, positive Y."""
PART = "electronic_ic_optocoupler_dual_high_gain_soic_8_broadcom_hcpl_073l_500e"
PACKAGE = "hcpl_073l_so8"
PAGE = 4
BOUNDS = [5.994, 5.080, 3.378]
MATERIALS = {"coating": ("plastic", [.018, .017, .019], .40),
             "termination": ("metal", [.71, .69, .64], .30)}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .203)).rect(3.60, 4.75)
            .workplane(offset=1.32).rect(3.937, 5.08)
            .workplane(offset=.228).rect(3.937, 5.08)
            .workplane(offset=1.627).rect(3.53, 4.68).loft(ruled=True))
    bevel = (cq.Workplane("XZ", origin=(0, 3, 0))
             .polyline([(-2, 2.711), (-2, 3.5), (-1.211, 3.5)]).close().extrude(6))
    dimple = cq.Workplane("XY", origin=(-.92, 1.52, 3.26)).circle(.46).extrude(.2)
    yield "coating", body.cut(bevel).cut(dimple).edges('%Circle').fillet(.025).val()
    profile = [(1.92, 1.752), (2.39, 1.752), (2.65, .228), (2.997, .228),
               (2.997, 0), (2.46, 0), (2.20, 1.524), (1.92, 1.524)]
    for y in (1.905, .635, -.635, -1.905):
        for side in (-1, 1):
            outline = [(side*x, z) for x, z in profile]
            foot = cq.Workplane("XZ", origin=(0, y+.203, 0)).polyline(outline).close().extrude(.406)
            yield "termination", foot.edges("|Y").fillet(.085).val()
