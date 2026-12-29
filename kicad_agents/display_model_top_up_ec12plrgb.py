"""Top-Up EC12PSD-062 Rev B. Positive Y is the five-terminal side."""
PART = "electronic_switch_rotary_encoder_24_pulse_rgb_push_button_through_hole_top_up_ec12plrgbsdvbf_d_25k_24_24c_8ru_r"
PACKAGE = "ec12plrgb_8ru"
PAGE = 1
BOUNDS = [14., 15.1, 28.4]
MATERIALS = {
    "coating": ("plastic", [.014, .014, .015], .35),
    "termination": ("metal", [.61, .59, .55], .26),
    "frame": ("metal", [.52, .51, .47], .29),
    "washer": ("metal", [.42, .45, .47], .36),
    "shaft": ("plastic", [.70, .73, .76], .25),
    "collar": ("metal", [.52, .54, .53], .22),
}


def solids():
    import math
    import cadquery as cq

    def block(x, y, z, w, h, d):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,h,d,centered=(True,True,False))

    def disc(z, r, d):
        return cq.Workplane("XY", origin=(0,0,z)).circle(r).extrude(d)

    yield "coating", block(0,0,3.1,12.4,13.2,7.35).edges("|Z").fillet(1.25).val()
    yield "frame", block(0,0,10.45,12.4,13.2,.45).edges("|Z").fillet(1.05).val()
    for s in (-1,1):
        yield "frame", block(6.4*s,0,8.25,.4,10,2.65).val()
        for sign in (-1,1):
            yield "frame", block(6.4*s,sign*4.28,3.55,.4,1.44,4.7).val()
        # Spring clips flare out below the seating plane.
        profile = [(s*x,z) for x,z in [(5.4,0),(5.8,0),(6.3,.64),(5.8,1.5),
                   (5.8,3.12),(5.4,3.12),(5.4,1.43),(5.85,.64)]]
        yield "frame", cq.Workplane("XZ",origin=(0,.86,0)).polyline(profile).close().extrude(1.72).val()
        yield "frame", block(6.1*s,0,3.1,1.8,1.72,.38).val()
    for y, positions, z, w in [(7.,[-4,-2,0,2,4],7.45,.8),(-7.5,[-2.5,0,2.5],6.5,.9)]:
        for x in positions:
            leg = block(x,y,0,w,.6,z).edges("<Z").chamfer(.10)
            shoulder = block(x,(abs(y)+6.45)*(.5 if y>0 else -.5),z-.64,w,abs(y)-6.45,.64)
            yield "termination", leg.union(shoulder).val()

    # Washer and 11 mm across-flats nut loosely installed at the base.
    yield "washer", disc(10.9,7,.40).cut(disc(10.8,4.50,.8)).edges().fillet(.06).val()
    nut = cq.Workplane("XY",origin=(0,0,11.3)).polygon(6,22/math.sqrt(3)).extrude(2)
    yield "collar", nut.cut(disc(11.,4.45,3)).edges("not |Z").chamfer(.16).val()
    sleeve = disc(10.9,4.16,7.).cut(disc(10.8,3.03,7.3))
    yield "collar", sleeve.val()
    for j in range(9):
        ring = disc(11.02+.75*j,4.5,.52).cut(disc(10.95+.75*j,4.14,.7))
        yield "collar", ring.edges().chamfer(.15).val()
    yield "shaft", disc(10.9,3,10.5).val()
    teeth = [(r*math.cos(i*math.pi/24),r*math.sin(i*math.pi/24))
             for i in range(48) for r in [3. if i%2==0 else 2.81]]
    spindle = cq.Workplane("XY",origin=(0,0,21.4)).polyline(teeth).close().extrude(7.)
    yield "shaft", spindle.edges(">Z").chamfer(.16).val()
