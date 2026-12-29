"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_switch_rotary_encoder_24_pulse_push_button_through_hole_bourns_pec11r_4215f_s0024"
PACKAGE = "pec11r4215f"
BOUNDS = [14, 15.1, 25.2]
PAGE = 1
MATERIALS = {
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'dark': ('metal', [0.19, 0.174, 0.16], 0.42),
    'pcb': ('plastic', [0.026, 0.145, 0.075], 0.4),
    'black': ('plastic', [0.018, 0.019, 0.024], 0.39),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    yield "black", box(0, 0, 3.7, 12.1, 13.4, 5.75).edges("|Z").fillet(.8).val()
    yield "pcb", box(0, 0, 3.82, 12.3, 13.28, .8).val()
    lid = box(0, 0, 9.45, 12.5, 13.4, .75).edges("|Z").fillet(.9)
    for s in (-1, 1):
        for t in (-1, 1):
            lid = lid.cut(disc(4.2*s, 5*t, 9.4, .53, 1))
        yield "termination", box(6.1*s, 0, 4.1, .3, 9, 5.8).val()
        yield "termination", box(6.6*s, 0, .5, .8, 2.1, 4.4).edges("<Z").chamfer(.18).val()
        yield "termination", box(6.3*s, 0, 4.6, 1, 2.1, .5).val()
    yield "termination", lid.val()
    for y, xs in ((-7.5, [-2.5, 0, 2.5]), (7, [-2.5, 2.5])):
        for x in xs:
            yield "termination", box(x, y, 0, .6, .6, 5).edges("<Z").chamfer(.1).val()
            yield "termination", box(x, y*.91, 4.7, .8, 1.8, .5).val()
    yield "dark", disc(0, 0, 10.2, 3.2, 5).val()
    for i in range(6):
        yield "termination", disc(0, 0, 10.25+i*.75, 3.5, .53).edges().chamfer(.17).val()
    shaft = disc(0, 0, 15.2, 3, 10).edges(">Z").chamfer(.5)
    yield "termination", shaft.cut(box(0, 3, 18.2, 7, 3, 8)).val()
