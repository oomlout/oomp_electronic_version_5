"""Everlight DSE-0001349 rev 6 p.9 rotated 180 degrees. Unlit."""
PART = "electronic_led_plcc_4_rgb_common_anode_everlight_67_23_r6ghbhc_b01_2t"
PACKAGE = "everlight_67_23"
PAGE = 9
BOUNDS = [3.5, 2.8, 1.9]
MATERIALS = {
    "ceramic": ("plastic", [.93, .92, .89], .34),
    "termination": ("metal", [.71, .72, .71], .24),
    "pin_indicator": ("metal", [.76, .57, .25], .23),
    "coating": ("lens", [.95, .96, .98], .15),
}


def solids():
    import cadquery as cq

    # The reflector recess and truncated corner are visible from above.
    base = cq.Workplane("XY", origin=(0, 0, .15)).rect(3.2, 2.8).extrude(.8)
    yield "ceramic", base.edges("|Z").fillet(.045).val()
    top = cq.Workplane("XY", origin=(0, 0, .95)).rect(3.2, 2.7).extrude(.95)
    index = (cq.Workplane("XY", origin=(0, 0, 1.40))
             .polyline([(-1.7, 1.45), (-1.7, .77), (-1.02, 1.45)]).close().extrude(.55))
    aperture = (cq.Workplane("XY", origin=(0, 0, 1.05)).rect(2.28, 1.78)
                .workplane(offset=.85).rect(2.64, 2.14).loft()
                .edges("not (>Z or <Z)").fillet(.32))
    yield "ceramic", top.cut(aperture).cut(index).val()
    for x, y in [(-.54, .48), (-.54, -.48), (.54, -.48)]:
        yield "pin_indicator", cq.Workplane("XY", origin=(x, y, 1.05)).rect(.31, .31).extrude(.05).val()
    yield "coating", aperture.val()
    for side in (-1, 1):
        outline = [(.95, 0), (1.75, 0), (1.75, .95), (1.6, .95), (1.6, .15), (.95, .15)]
        for y in (-.725, .725):
            wrap = (cq.Workplane("XZ", origin=(0, y+.375, 0))
                    .polyline([(side*x, z) for x, z in outline]).close().extrude(.75))
            yield "termination", wrap.edges("|Y").fillet(.035).val()
