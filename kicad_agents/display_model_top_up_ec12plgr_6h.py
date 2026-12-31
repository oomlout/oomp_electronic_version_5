"""Top-Up EC12PSD-010-2 A. Positive Y is the four-terminal side."""
PART = "electronic_switch_rotary_encoder_red_green_push_button_through_hole_top_up_ec12plgrsdvf_d_25k_24_32_07_6h_h"
PACKAGE = "ec12plgr_6h"
PAGE = 1
BOUNDS = [14., 14.8, 28.2]
MATERIALS = {
    "coating": ("plastic", [.022, .021, .019], .38),
    "termination": ("metal", [.68, .64, .59], .29),
    "frame": ("metal", [.53, .53, .51], .28),
    "shaft": ("plastic", [.72, .74, .77], .23),
    "collar": ("metal", [.55, .54, .52], .24),
}


def solids():
    import math
    import cadquery as cq

    def block(x, y, z, w, h, d):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, h, d, centered=(True, True, False))

    def disc(z, r, d, x=0, y=0):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(d)

    # Board seating plane at z=3.2, including the estimated hook overhang.
    yield "coating", block(0, 0, 3.2, 12.4, 13.2, 6.9).edges("|Z").fillet(1.03).val()
    yield "frame", block(0, 0, 10.1, 12.4, 13.2, .4).edges("|Z").fillet(1.02).val()
    for s in (-1, 1):
        yield "frame", block(s*6.4, 0, 8.4, .4, 11.0, 2.1).edges("|Z").fillet(.10).val()
        for side in (-1, 1):
            yield "frame", block(s*6.4, side*4.28, 3.63, .4, 1.44, 4.77).val()
            yield "frame", disc(10.5, .45, .48, s*4.1, side*5.1).edges(">Z").fillet(.09).val()
        # Section of the formed spring is illustrative. Check aperture fit separately.
        profile = [(s*x, z) for x, z in [(5.4, 0), (5.8, 0), (6.31, .72), (5.8, 1.56),
                   (5.8, 3.2), (5.4, 3.2), (5.4, 1.47), (5.86, .72)]]
        yield "frame", cq.Workplane("XZ", origin=(0, 1, 0)).polyline(profile).close().extrude(2.).val()
        yield "frame", block(s*6.6, 0, 3.2, .8, 2., .57).edges("|Z").fillet(.12).val()

    # SW02 leads 0.8 x 0.3 and SW01 0.9 x 0.3. Projections are 2.9 and 2.8.
    for y, xs, z0, z1, w in [(7., [-3, -1, 1, 3], .3, 4.17, .8), (-7.5, [-2.5, 0, 2.5], .4, 7.85, .9)]:
        for x in xs:
            leg = block(x, y, z0, w, .3, z1-z0).edges("<Z and |Y").fillet(.24)
            shoulder = block(x, (abs(y)+6.5)*(.5 if y > 0 else -.5), z1-.3, w, abs(y)-6.5, .3)
            yield "termination", leg.union(shoulder).val()

    # Smooth 7 mm collar, no nut or threaded bushing shown on this drawing.
    yield "collar", disc(10.5, 3.5, 5.).cut(disc(10.45, 3.04, 5.1)).edges(">Z").chamfer(.09).val()
    yield "shaft", disc(10.5, 3, 10.7).edges(">Z").chamfer(.1).val()
    teeth = [(r*math.cos(i*math.pi/18), r*math.sin(i*math.pi/18))
             for i in range(36) for r in [3. if i%2 == 0 else 2.59]]
    spindle = cq.Workplane("XY", origin=(0, 0, 21.2)).polyline(teeth).close().extrude(7.)
    yield "shaft", spindle.edges(">Z").chamfer(.18).val()
