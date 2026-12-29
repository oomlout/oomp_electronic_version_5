"""Adafruit 2765. Approximate neutral slider, local board coordinates, mm."""
PART = "electronic_potentiometer_joystick_18_mm_10000_ohm_adafruit_2765"
MPN = "2765"
REVIEWED_FOOTPRINT = "OOMP_Custom:" + PART
ONLINE_DRAWING = "https://cdn-shop.adafruit.com/product-files/2765/P2765.jpg"
PACKAGE = "adafruit_2765"
BOUNDS = [18.1, 18.225, 15.6]
MATERIALS = {"coating": ("plastic", [.013, .014, .017], .49),
             "ceramic": ("plastic", [.022, .023, .026], .54),
             "termination": ("metal", [.70, .68, .65], .30),
             "shield": ("metal", [.52, .51, .49], .40)}


def solids():
    import cadquery as cq
    from math import sqrt
    def block(x, y, z, a, b, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, h, centered=(True, True, False))

    def disc(z, r, h):
        return cq.Workplane("XY", origin=(0, 0, z)).circle(r).extrude(h)

    for v in (-6, 6):
        yield "coating", (cq.Workplane("XY", origin=(v, -v, -1.60)).circle(.71)
                          .extrude(1.8).edges("<Z").chamfer(.19).val())
    yield "coating", (block(0, 0, .09, 17.3, 17.55, 5.76)
                      .edges("|Z").chamfer(3.).edges("<Z").fillet(.32).val())
    cover = block(0, 0, 5.85, 17.30, 17.55, .20).edges("|Z").chamfer(3.0)
    yield "shield", cover.faces(">Z").workplane().hole(10.25).val()
    for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for a in (-4.28, 4.28):
            clip = block(0, 8.75 if sx else 8.875, 2.28, 2.55, .20, 3.77)
            clip = clip.cut(block(0, 8.8, 2.90, 1.63, 1., 2.15))
            if sx:
                clip = clip.rotate((0, 0, 0), (0, 0, 1), -90*sx)
            elif sy < 0:
                clip = clip.rotate((0, 0, 0), (0, 0, 1), 180)
            yield "shield", clip.translate((a*sy, a*sx, 0)).val()
    for v in (-2, 0, 2):
        for angle in (0, -90):
            tail = (block(v, 9., -3.6, .60, .50, 4.72).edges("<Z").chamfer(.15)
                    .union(block(v, 8.78, .73, .60, .91, .39)))
            yield "termination", tail.rotate((0, 0, 0), (0, 0, 1), angle).val()
    yield "coating", disc(5.82, 4.95, .47).val()
    yield "ceramic", disc(6.29, 7.08, .72).edges().chamfer(.16).val()
    yield "coating", disc(7., 2.25, 3.95).val()
    yield "ceramic", disc(10.93, 5.64, .91).edges().chamfer(.24).val()
    # Low pyramids reproduce the diagonal cross-hatch without a bitmap.
    bump = (cq.Workplane("XY", origin=(0, 0, 11.84)).polygon(4, .65)
            .workplane(offset=.16).polygon(4, .24).loft(ruled=True).val())
    bumps = []
    for i in range(-10, 11):
        for j in range(-10, 11):
            if i*i + j*j > 100:
                continue
            x, y = (i+j)*.52/sqrt(2), (i-j)*.52/sqrt(2)
            bumps.append(bump.translate((x, y, 0)))
    yield "ceramic", cq.Compound.makeCompound(bumps)
