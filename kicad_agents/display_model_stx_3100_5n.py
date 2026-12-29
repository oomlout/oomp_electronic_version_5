"""Kycon STX-3100-5N A5 front and side views. X=0 is the housing front."""
PART = "electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_kycon_stx_3100_5n"
PACKAGE = "stx_3100_5n"
BOUNDS = [14.1, 12, 13]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.018, .018, .021], .4),
             "termination": ("metal", [.68, .66, .61], .24),
             "pin_indicator": ("metal", [.50, .49, .47], .36)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    def axis(x):
        return cq.Workplane("YZ", origin=(x, 0, 5))

    bore = axis(-4).circle(1.8).extrude(14.61)
    frame = box(5.3, 0, 4.55, 10.6, 12, 8).edges("|X").chamfer(.70)
    frame = frame.cut(box(1, 0, 5, 2.1, 8.7, 9.2))
    frame = frame.cut(box(9.5, 0, 5, 3.3, 13, 1.0))
    frame = frame.cut(cq.Workplane("XZ", origin=(7.85, 6.5, 5)).circle(.50).extrude(13))
    for s in (-1, 1):
        frame = frame.union(box(2.05, s*4.75, 8.86, 4.1, 2.25, 1.28))
        frame = frame.union(box(5.1, s*4.9, .32, 6.2, 2.2, .64))
        for x in (1.12, 2.91, 5.35, 7.3, 9.11):
            frame = frame.cut(box(x, s*4.52, 8.9, 1.15, 1.13, 2.02))
    yield "coating", frame.cut(bore).val()
    collar = axis(-3.5).circle(3).circle(1.8).extrude(3.5).edges("<X").chamfer(.20)
    yield "termination", collar.val()
    shield = box(1.025, 0, 5, 2.05, 8.68, 7.6).edges("|X").fillet(.22)
    yield "pin_indicator", shield.cut(bore).val()
    for x, y in ((3, -5), (3, 5), (8, 0)):
        peg = (cq.Workplane("XY", origin=(x, y, -.50)).circle(.66)
               .extrude(1.06).edges("<Z").chamfer(.10))
        yield "coating", peg.val()
    for y in (-5, -2.5, 2.5, 5):
        offset = {5: .72, -5: -.72, 2.5: 0, -2.5: .48}[y]
        points = [(y+dy, z) for dy, z in [(-.16, .58), (-.16, -.32),
                  (offset-.16, -1.72), (-.16, -2.87), (-.16, -3.5),
                  (.16, -3.5), (.16, -2.87), (offset+.16, -1.72),
                  (.16, -.32), (.16, .58)]]
        tail = cq.Workplane("YZ", origin=(7.5, 0, 0)).polyline(points).close().extrude(1)
        yield "pin_indicator", tail.edges("|Y and <Z").fillet(.38).val()
    tail = [(2.8, .6), (2.8, -.35), (2.1, -1.7), (2.8, -2.8), (2.8, -3.5),
            (3.2, -3.5), (3.2, -2.8), (2.5, -1.7), (3.2, -.35), (3.2, .6)]
    yield "termination", cq.Workplane("XZ", origin=(0, .5, 0)).polyline(tail).close().extrude(1).val()
