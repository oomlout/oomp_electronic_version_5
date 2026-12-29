"""Taiwan Alpha SR2512F 16F. SP14040026 p.2. Hardware shown fitted."""
import math

PART = "electronic_switch_rotary_through_hole_1_pole_10_position_taiwan_alpha_sr2512f_0110_16f2b_c9_s_k"
PACKAGE = "alpha_sr2512f_0110"
BOUNDS = [25., 31., 33.]
PAGE = 2
MATERIALS = {
    "ceramic": ("plastic", [.79, .184, .026], .42),
    "termination": ("metal", [.64, .629, .61], .28),
    "steel": ("metal", [.54, .532, .519], .36),
    "contact": ("metal", [.61, .36, .124], .32),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disk(z, r, h, bore=0):
        w = cq.Workplane("XY", origin=(0, 0, z)).circle(r)
        return (w.circle(bore) if bore else w).extrude(h)

    for z in (4.5, 9.1):
        wafer = disk(z, 12.5, 1.5, 3.2).edges("%CIRCLE").fillet(.13)
        for sign in (-1, 1):
            wafer = wafer.union(box(0, sign*12.5, z, 5., 6., 1.5).edges("|Z").fillet(.65))
        # Split the circular faces at their X extrema so the mesh retains the diameter.
        half = wafer.val().intersect(box(0, 10., z-.1, 30., 20., 2.).val())
        yield "ceramic", half.fuse(half.mirror("XZ"))
    yield "ceramic", disk(6., 8.6, 3.1, 3.2).val()
    yield "steel", disk(4.5, 3.2, 12.5).val()
    for i in range(11):
        theta = 45-30*i if i < 10 else -90
        angle = math.radians(theta)
        radius = 10 if i < 10 else 5.5
        x, y = radius*math.cos(angle), radius*math.sin(angle)
        tail = box(x, y, 0, .4, 1., 6.5).edges("<Z").chamfer(.14)
        yield "termination", tail.rotate((x, y, 0), (x, y, 1), theta).val()
        leaf = box(radius-.93, 0, 6.1, 2.6, 1.58, .31)
        yield "contact", leaf.rotate((0, 0, 0), (0, 0, 1), theta).val()
    yield "steel", disk(10.6, 7.2, 4.48, 3.2).val()
    crown = disk(15.05, 12.2, .8, 4.35).edges("%CIRCLE").fillet(.11)
    for angle in range(0, 360, 30):
        slot = box(9.5, 0, 15., 1.25, 2.1, 1.).edges("|Z").fillet(.32)
        crown = crown.cut(slot.rotate((0, 0, 0), (0, 0, 1), angle))
    yield "termination", crown.val()
    for sign in (-1, 1):
        bracket = box(0, sign*13.34, 6., 7.8, .72, 9.85)
        bracket = bracket.union(box(0, sign*11.9, 15.05, 7.8, 3.6, .8))
        yield "termination", bracket.cut(box(0, sign*13.34, 11.25, 3.9, 2., 5.)).val()
    yield "steel", box(11.6, 0, 15.7, .8, 3., 3.25).val()
    yield "steel", disk(15.85, 6.6, 1.15, 3.2).val()
    yield "termination", disk(17, 4.18, 6., 3.18).val()
    for i in range(8):
        yield "steel", disk(17.04+.75*i, 4.5, .6, 4.18).edges("%CIRCLE").chamfer(.12).val()
    yield "termination", disk(17., 7.55, .56, 4.52).val()
    nut = cq.Workplane("XY", origin=(0, 0, 17.56)).polygon(6, 14.7).circle(4.53).extrude(1.76)
    yield "steel", nut.edges(">Z or <Z").chamfer(.21).val()
    shaft = disk(16.98, 3.175, 16.02).edges(">Z").chamfer(.5)
    yield "termination", shaft.cut(box(3.7, 0, 26., 4.4, 8., 7.2)).val()
