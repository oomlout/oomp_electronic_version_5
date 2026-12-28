"""Raytac MDBT50Q-1MV2. Antenna left, photographed 833–838 shield style."""
PART = "electronic_module_bluetooth_low_energy_nrf52840_raytac_mdbt50q_1mv2"
PACKAGE = "raytac_mdbt50q_1mv2"
BOUNDS = [15.5, 10.5, 2.05]
PAGE = 21
MARKING = dict(policy="verified_literal", text="Raytac Corporation\nFCC ID: SH6MDBT50Q\nIC: 8017A-MDBT50Q\nModel No.: MDBT50Q",
               maximum_width_mm=8.70, maximum_height_mm=4.38, physical_aspect=True,
               offset_x_mm=1.90)
INK = ("plastic", [.85, .85, .82], .47)
MATERIALS = {
    "ceramic": ("plastic", [.006, .053, .225], .36),
    "coating": ("metal", [.39, .39, .38], .36),
    "termination": ("metal", [.84, .53, .17], .28),
    "lens": ("metal", [.73, .72, .69], .24),
    "pin_indicator": ("plastic", [.032, .035, .048], .37),
}


def lands():
    """Top-view locations on the module underside rotated into display axes."""
    for y, xs in [
        (-4.65, [-3.75,-2.65,-1.85,-.25,.55,1.35,2.15,2.95,3.75]),
        (-3.75, [.15,.95,1.75,2.55,3.35]),
        (4.65, [6.15,5.35,4.55,3.75,2.95,1.35,.55,-.25,-1.85,-2.65,-3.75]),
        (3.75, [4.95-.80*i for i in range(11)]),
    ]:
        for x in xs:
            yield x, y, .40, .60
    for x, count in [(7.15,13),(6.25,6),(.55,6)]:
        for i in range(count):
            yield x, (i - (count-1)*.5)*.80, .60, .40


def solids():
    import cadquery as cq

    def box(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x,y,z)).box(a,b,c,centered=(True,True,False))

    for x,y,w,d in lands():
        yield "termination", box(x,y,0,w,d,.02).val()
    yield "ceramic", box(0,0,.02,15.5,10.5,.78).edges("|Z").fillet(.06).val()
    shield = box(1.90,0,.80,11.4,10.10,1.20).edges("|Z").fillet(.32).edges(">Z").fillet(.23)
    for side in (-1,1):
        for x in (-2.66,1.85,6.46):
            shield = shield.cut(box(x,5.05*side,.77,1.18,.24,.36))
    yield "coating", shield.val()
    for y in (-3.74,3.74):
        yield "lens", box(-6.50,y,.80,1.14,1.31,.12).edges("|Z").fillet(.09).val()
    yield "pin_indicator", box(-6.50,0,.92,1.,6.88,1.118).edges("|Z").fillet(.06).val()
    for y in (-3.71,3.71):
        yield "lens", box(-6.50,y,.92,1.13,.54,1.13).edges("|Z").fillet(.07).val()
    yield "lens", box(-6.50,-1.00,2.038,.98,2.0,.012).val()
