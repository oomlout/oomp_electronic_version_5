"""Suntan 3386U with finger knob. Datum z=0 at board surface."""
PART = "electronic_potentiometer_trimmer_through_hole_10_kilo_ohm_suntan_tsr_3386u_ey5_103_t"
PACKAGE = "tsr_3386u_ey5_103_t"
PAGE = 2
BOUNDS = [9.53, 9.53, 15.48]
MATERIALS = {"ceramic": ("plastic", [.021, .077, .30], .43),
             "knob": ("plastic", [.032, .115, .38], .46),
             "termination": ("metal", [.71, .72, .70], .24)}


def solids():
    from math import sin, cos, pi
    import cadquery as cq

    base = cq.Workplane("XY", origin=(0, 0, .38)).rect(9.53, 9.53).extrude(4.45)
    for x in (-4.43, 4.43):
        base = base.union(cq.Workplane("XY", origin=(x, 0, .21)).box(.67, 9.53, .42))
    for x in (-2.54, 0, 2.54):
        base = base.cut(cq.Workplane("XY", origin=(x, -4.64, 2.05)).box(.69, .59, 4.5))
        lead = cq.Workplane("XY", origin=(x, -.015, -5.07)).circle(.255).extrude(5.5)
        yield "termination", lead.edges("<Z").chamfer(.045).val()
    yield "ceramic", base.edges("|Z").fillet(.068).val()
    yield "termination", cq.Workplane("XY", origin=(3.45, -3.29, 4.82)).sphere(.27).val()

    def grip(radius, z):
        return [(cos(i*pi/64)*(radius-.14*(i%2)), sin(i*pi/64)*(radius-.14*(i%2)), z)
                for i in range(128)]

    ribs = [cq.Wire.makePolygon(grip(r, z), close=True) for r, z in ((4.19, 4.83), (3.68, 9.21))]
    knob = cq.Workplane("XY").newObject([cq.Solid.makeLoft(ribs, ruled=True)])
    crown = cq.Workplane("XY", origin=(0, 0, 9.20)).circle(3.30).extrude(1.21)
    crown = crown.edges(">Z").fillet(.12)
    crown = crown.cut(cq.Workplane("XY", origin=(0, 0, 10.21)).circle(2.98).extrude(.34))
    arrow = [(-.51, -2.795), (.51, -2.795), (.51, 1.11), (1.09, 1.11),
             (0, 2.795), (-1.09, 1.11), (-.51, 1.11)]
    key = cq.Workplane("XY", origin=(0, 0, 9.01)).polyline(arrow).close().extrude(1.60)
    yield "knob", knob.union(crown).cut(key).val()