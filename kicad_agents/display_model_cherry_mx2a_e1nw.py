"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_switch_keyboard_mx_tactile_clicky_blue_cherry_mx2a_e1nw"
PACKAGE = "cherry_mx2a_e1nw"
BOUNDS = [15.63, 15.63, 18.5]
PAGE = 3
MARKING = {'policy': 'verified_literal', 'text': 'CHERRY', 'rotation_degrees': 0, 'maximum_width_mm': 5.48, 'maximum_height_mm': 0.82, 'offset_y_mm': 4.05}
INK = ("plastic", [.048, .049, .054], .32)
MATERIALS = {
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'ceramic': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'pin_indicator': ('plastic', [0.012, 0.35, 0.78], 0.35),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    for x, y in ((2.54, 5.08), (-3.81, 2.54)):
        yield "termination", box(x, y, 0, .79, .26, 3.5).edges("<Z").chamfer(.09).val()
    for x in (-5.08, 0, 5.08):
        yield "ceramic", disc(x, 0, .25, .79 if x else 1.93, 3.25).edges("<Z").chamfer(.15).val()
    base = box(0, 0, 3.5, 13.85, 13.85, 4.9).edges("|Z").fillet(.4)
    lip = box(0, 0, 8.4, 15.63, 15.63, .78).edges("|Z").fillet(.54)
    cover = (cq.Workplane("XY", origin=(0, 0, 9.18)).rect(15.1, 15.1)
             .workplane(offset=5.35).rect(11.8, 11.8).loft().edges(">Z").fillet(.21))
    cover = lip.union(cover).cut(box(0, 0, 8.3, 7.6, 6.05, 7))
    for x in (-3.81, -1.27, 1.27, 3.81):
        base = base.cut(disc(x, -5.08, 3, .48, 6))
    cover = cover.cut(box(0, -5.08, 8.2, 8.7, 2, 7)).cut(disc(0, -5.08, 8.2, 1.7, 7))
    for x in (-5.55, 5.55):
        for y in (-4.6, 4.6):
            cover = cover.cut(box(x, y, 8.2, 1.52, 2.9, 7))
    yield "ceramic", base.val()
    yield "coating", cover.val()
    stem = box(0, 0, 8.4, 7.08, 5.62, 6.4).edges("|Z").fillet(.26)
    cross = box(0, 0, 14.8, 4, 1.1, 3.7).union(box(0, 0, 14.8, 1.26, 4, 3.7))
    yield "pin_indicator", stem.union(cross).edges(">Z").fillet(.09).val()
