"""Omron A6S-2101-H, p.3. Printed ON runs down the right in board axes."""
PART = "electronic_switch_dip_switch_surface_mount_spst_2_position_recessed_actuator_omron_a6s_2101_h"
PACKAGE = "a6s_2101_h"
PAGE = 3
BOUNDS = [9.8, 6.02, 3.70]
MATERIALS = {"ceramic": ("plastic", [.022, .023, .022], .46),
             "slider": ("plastic", [.83, .83, .70], .46),
             "legends": ("plastic", [.73, .76, .79], .47),
             "termination": ("metal", [.81, .58, .21], .32)}


def solids():
    import cadquery as cq

    case = (cq.Workplane("XY", origin=(0, 0, .70)).rect(5.4, 5.4)
            .workplane(offset=.78).rect(6.20, 6.02)
            .workplane(offset=1.99).rect(6.20, 6.02).loft(ruled=True))
    lid = cq.Workplane("XY", origin=(0, 0, 3.58)).box(6.14, 5.98, .23)
    case = case.union(lid.edges().fillet(.055))
    for y, pair in ((1.27, "1O"), (-1.27, "2N")):
        slot = cq.Workplane("XY", origin=(0, y, 3.39)).box(3.46, 1.36, 1.42)
        case = case.cut(slot.edges("|Z").fillet(.09))
        slider = cq.Workplane("XY", origin=(-.79, y, 3.12)).box(1.04, 1.28, .91)
        yield "slider", slider.edges().fillet(.07).val()
        for s, glyph in zip((-1, 1), pair):
            label = cq.Workplane("XY").text(glyph, 1.05, .005, font="Arial", combine=False)
            yield "legends", label.val().rotate((0, 0, 0), (0, 0, 1), -90).translate((s*2.39, y, 3.695))
            profile = [(3, 1.54), (3.80, 1.54), (4.38, .25), (4.9, .25),
                       (4.9, 0), (4.20, 0), (3.62, 1.29), (3, 1.29)]
            leg = (cq.Workplane("XZ", origin=(0, y+.55, 0))
                   .polyline([(s*x, z) for x, z in profile]).close().extrude(1.1))
            yield "termination", leg.edges("|Y").fillet(.095).val()
    yield "ceramic", case.val()