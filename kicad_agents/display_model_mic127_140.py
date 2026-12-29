"""C-YL-ED-01391 A, pages 1 and 2. Insert from +Y. Seating plane Z=0."""
PART = "electronic_connector_card_edge_1_27_mm_pitch_surface_mount_right_angle_40_pin_micro_bit_yu_liang_mic127_140_001"
PACKAGE = "mic127_140_001"
PAGE = 1
BOUNDS = [56.8, 12.2, 12.2]
MATERIALS = {"ceramic": ("plastic", [.026, .028, .032], .44),
             "termination": ("metal", [.64, .64, .62], .29),
             "pin_indicator": ("metal", [.83, .52, .19], .27)}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    body = block(0, -.3, 6.2, 56.8, 10.6, 8.).edges("|Y and >Z").fillet(1.60)
    body = body.cut(block(0, .65, 6.42, 51.8, 9.1, 1.76))
    body = body.cut(block(0, -5.52, 9.73, 57, .45, 2.3))
    for s in (-1, 1):
        support = block(13*s, -.30, 1.1, 1.75, 10.6, 2.2)
        peg = cq.Workplane("XY").center(13*s, .70).circle(.75).extrude(-1.25)
        yield "ceramic", support.union(peg.edges("<Z").chamfer(.19)).val()
        rail = block(27*s, -.30, 1.1, 2.8, 10.6, 2.2)
        yield "ceramic", rail.cut(block(27*s, 2.36, 1., .38, 1.6, 3.)).val()
        latch = block(27*s, 2.36, .1, .30, 1.50, 4.2)
        latch = latch.cut(block(27*s, 2.36, -1., .55, .48, 1.02).edges("|X").fillet(.225))
        yield "termination", latch.val()
    yield "ceramic", body.val()
    for i in range(40):
        x = (i - 19.5)*1.27
        spring = [(-3.92, 7.45), (4.5, 7.45), (4.18, 7.04), (3.73, 6.95),
                  (1.1, 7.19), (-3.92, 7.19)]
        yield "pin_indicator", (cq.Workplane("YZ", origin=(x-.25, 0, 0))
                                .polyline(spring).close().extrude(.50).val())
        foot = [(-7.2, 0), (-5.24, 0), (-5.24, 2.2), (-5.49, 2.2),
                (-5.49, .25), (-7.2, .25)]
        yield "termination", (cq.Workplane("YZ", origin=(x-.25, 0, 0))
                              .polyline(foot).close().extrude(.50).edges("|X").fillet(.07).val())
