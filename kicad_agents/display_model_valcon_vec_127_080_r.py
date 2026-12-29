"""Valcon 80-way VEC. Slot faces -Y, PCB at Z=0, A1 at left rear."""
PART = "electronic_connector_card_edge_1_27_mm_pitch_through_hole_right_angle_80_pin_micro_bit_valcon_vec_127_080_r"
PACKAGE = "vec_127_080_r"
PAGE = 1
BOUNDS = [56.9, 21.37, 11.68]
MATERIALS = {
    "ceramic": ("plastic", [.015, .016, .019], .43),
    "termination": ("metal", [.65, .64, .60], .32),
    "pin_indicator": ("metal", [.81, .51, .16], .29),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    # 14 mm front housing and rear comb. Sight openings above and below slot.
    face = -10.685
    body = box(0, face+7, 4.44, 56.9, 14., 8.88).edges("|Y").fillet(.35)
    body = body.cut(box(0, face+5.61, 4.44, 52.07, 11.64, 1.90))
    xs = [(i-19.5)*1.27 for i in range(40)]
    vents = (cq.Workplane("XZ", origin=(0, face+11.5, 0))
             .pushPoints([(x, z) for x in xs for z in (1.53, 7.35)])
             .rect(.82, 1.80).extrude(11.6, combine=False))
    body = body.cut(vents)
    index = (cq.Workplane("XZ", origin=(0, face+.16, 0))
             .polyline([(-27.9, 7.35), (-26.45, 6.53), (-26.45, 8.17)])
             .close().extrude(.25))
    yield "ceramic", body.cut(index).val()
    yield "ceramic", box(0, 7., .89, 56.9, 7.37, 1.78).edges("|Z").fillet(.16).val()
    for i, x in enumerate(xs):
        for row, sign in enumerate((1, -1)):
            y = 9.615 - (2*row+i%2)*1.9
            z = 4.44 + sign*2.55
            tail = [(3.315, z+.15), (y-.18, z+.15), (y+.15, z-.18),
                    (y+.15, -2.8), (y-.15, -2.8), (y-.15, z-.35),
                    (y-.35, z-.15), (3.315, z-.15)]
            yield "termination", (cq.Workplane("YZ", origin=(x-.275, 0, 0))
                                  .polyline(tail).close().extrude(.55).val())
            blade = [(face+d, 4.44+sign*h) for d, h in [
                (.8, 1.35), (3.5, .30), (7.9, 1.7), (8., 1.98),
                (3.5, .56), (.8, 1.62)]]
            yield "pin_indicator", (cq.Workplane("YZ", origin=(x-.275, 0, 0))
                                    .polyline(blade).close().extrude(.55).val())
