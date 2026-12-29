"""Omron A6H-2101, p.2. Printed ON runs down the right in board axes."""
PART = "electronic_switch_dip_switch_surface_mount_spst_2_position_recessed_actuator_omron_a6h_2101"
PACKAGE = "a6h_2101"
PAGE = 2
BOUNDS = [6.70, 3.77, 1.55]
MATERIALS = {"ceramic": ("plastic", [.022, .023, .022], .46),
             "slider": ("plastic", [.83, .83, .70], .46),
             "legends": ("plastic", [.73, .76, .79], .47),
             "termination": ("metal", [.81, .58, .21], .32)}


def solids():
    import cadquery as cq

    case = (cq.Workplane("XY", origin=(0, 0, .1)).rect(4.18, 3.56)
            .workplane(offset=.45).rect(4.5, 3.77)
            .workplane(offset=.81).rect(4.50, 3.77).loft(ruled=True))
    lid = cq.Workplane("XY", origin=(0, 0, 1.45)).box(4.47, 3.74, .19)
    case = case.union(lid.edges().fillet(.035))
    for y, pair in ((.635, "1O"), (-.635, "2N")):
        slot = cq.Workplane("XY", origin=(0, y, 1.38)).box(2.12, .77, .94)
        case = case.cut(slot.edges("|Z").fillet(.06))
        slider = cq.Workplane("XY", origin=(-.44, y, 1.21)).box(.80, .69, .57)
        yield "slider", slider.edges().fillet(.04).val()
        for s, glyph in zip((-1, 1), pair):
            label = cq.Workplane("XY").text(glyph, .78, .005, font="Arial", combine=False)
            cy = y if s < 0 else y * .57
            yield "legends", label.val().rotate((0, 0, 0), (0, 0, 1), -90).translate((s*1.66, cy, 1.545))
            profile = [(2.18, .68), (2.63, .68), (2.85, .14), (3.35, .14),
                       (3.35, 0), (2.75, 0), (2.53, .54), (2.18, .54)]
            leg = (cq.Workplane("XZ", origin=(0, y+.30, 0))
                   .polyline([(s*x, z) for x, z in profile]).close().extrude(.60))
            yield "termination", leg.edges("|Y").fillet(.048).val()
    yield "ceramic", case.val()
