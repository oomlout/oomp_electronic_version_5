"""Lite-On 6N137S-L, drawing 2.3 rotated clockwise into KiCad axes."""
PART = "electronic_ic_optocoupler_logic_output_optocoupler_smdip_8_lite_on_6n137s_ta1_l"
PACKAGE = "smdip_8_lite_on"
PAGE = 3
BOUNDS = [10.16, 9.68, 3.85]
MARKING = dict(policy="verified_literal", text="6N137", rotation_degrees=270,
               maximum_width_mm=3.25, maximum_height_mm=.85, offset_x_mm=.40, physical_aspect=True)
INK = ("plastic", [.45, .37, .32], .47)
MATERIALS = {"coating": ("plastic", [.027, .024, .035], .46),
             "index": INK,
             "termination": ("metal", [.71, .69, .67], .28)}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .35)).rect(5.82, 9.32)
            .workplane(offset=1.62).rect(6.5, 9.68)
            .workplane(offset=.26).rect(6.5, 9.68)
            .workplane(offset=1.62).rect(5.86, 9.32).loft(ruled=True))
    ledge = cq.Workplane("XY", origin=(-3.11, 0., 3.83)).box(1.86, 10., .4)
    dot = cq.Workplane("XY", origin=(-1.52, 3.65, 3.84)).circle(.29).extrude(.01)
    yield "coating", body.cut(ledge).cut(dot).val()
    yield "index", dot.val()
    profile = [(3.19, 2.23), (3.81, 2.23), (4.34, .26), (5.08, .26),
               (5.08, 0), (4.08, 0), (3.55, 1.97), (3.19, 1.97)]
    for y in (3.81, 1.27, -1.27, -3.81):
        for side in (-1, 1):
            outline = [(side*x, z) for x, z in profile]
            foot = cq.Workplane("XZ", origin=(0, y+.60, 0)).polyline(outline).close().extrude(1.20)
            yield "termination", foot.edges("|Y").fillet(.10).val()
