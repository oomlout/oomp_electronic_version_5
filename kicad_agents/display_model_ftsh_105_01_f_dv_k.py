"""Samtec FTSH-105-01-F-DV-K, top view as in print FZ. Key notch at -Y."""
PART = "electronic_connector_header_1_27_mm_pitch_surface_mount_dual_row_10_pin_keyed_samtec_ftsh_105_01_f_dv_k"
PACKAGE = "ftsh_105_01_f_dv_k"
BOUNDS = [6.35, 5.84, 6.12]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.014, .015, .017], .32),
    "pin_indicator": ("metal", [.97, .68, .23], .22),
    "termination": ("metal", [.65, .67, .69], .31),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    outline = []
    for i in range(5):
        x = (i-2)*1.27
        outline.extend([(x-.635, 1.14), (x-.49, 1.715), (x+.49, 1.715)])
    outline += [(3.175, 1.14)]
    outline += [(x, -y) for x, y in reversed(outline)]
    positions = [(i*1.27, y) for i in range(-2, 3) for y in (-.635, .635)]
    body = (cq.Workplane("XY", origin=(0, 0, .41)).polyline(outline).close().extrude(2.51)
            .edges("|Z").fillet(.075))
    body = body.cut(cq.Workplane("XY").pushPoints(positions).rect(.42, .42).extrude(3))
    front = box(0, -2.12, .41, 5.08, .86, 5.71).cut(box(0, -2.12, 2.92, 2.16, 1., 3.3))
    back = box(0, 2.12, .41, 5.08, .86, 5.71)
    yield "ceramic", body.union(front).union(back).edges(">Z").fillet(.035).val()
    post = (cq.Workplane("XY").rect(.41, .41).extrude(3.05)
            .edges(">Z").chamfer(.24, .108).val())
    for x, y in positions:
        sign = 1 if y > 0 else -1
        lead = (cq.Workplane("YZ", origin=(x-.205, 0, 0))
                .moveTo(.43, 2.92).lineTo(.43, .51).radiusArc((.94, 0), -.51)
                .lineTo(2.92, 0).lineTo(2.92, .41).lineTo(.94, .41)
                .radiusArc((.84, .51), .10).lineTo(.84, 2.92).close().extrude(.41))
        yield "termination", (lead if sign > 0 else lead.mirror("XZ")).val()
        yield "pin_indicator", post.translate((x, y, 2.92))
