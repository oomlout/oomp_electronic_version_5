"""onsemi 709AC gull-wing case. Pin one upper left in KiCad axes."""
PART = "electronic_ic_optocoupler_single_high_gain_smdip_8_onsemi_6n138sm"
PACKAGE = "smdip_8_709ac"
PAGE = 1
BOUNDS = [10.20, 9.655, 4.46]
MARKING = dict(policy="verified_literal", text="6N138", rotation_degrees=270,
               maximum_width_mm=4.2, maximum_height_mm=1.30, offset_x_mm=.87, physical_aspect=True)
INK = ("plastic", [.78, .78, .75], .42)
MATERIALS = {"coating": ("plastic", [.018, .017, .019], .40),
             "termination": ("metal", [.71, .69, .64], .30)}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .65)).rect(6.1, 9.16)
            .workplane(offset=1.62).rect(6.6, 9.655)
            .workplane(offset=.30).rect(6.6, 9.655)
            .workplane(offset=1.89).rect(6.1, 9.16).loft(ruled=True))
    dimple = cq.Workplane("XY", origin=(-2.03, 3.33, 4.28)).circle(.49).extrude(.23)
    yield "coating", body.cut(dimple).edges('%Circle').fillet(.035).val()
    profile = [(3.44, 2.57), (4.05, 2.57), (4.34, .30), (5.10, .30),
               (5.10, 0), (4.08, 0), (3.79, 2.27), (3.44, 2.27)]
    for y in (3.81, 1.27, -1.27, -3.81):
        for side in (-1, 1):
            outline = [(side*x, z) for x, z in profile]
            foot = cq.Workplane("XZ", origin=(0, y+.245, 0)).polyline(outline).close().extrude(.49)
            tab = cq.Workplane("XY", origin=(3.48*side, y, 2.42)).box(.48, 1.40, .30)
            yield "termination", foot.edges("|Y").fillet(.10).union(tab).val()
