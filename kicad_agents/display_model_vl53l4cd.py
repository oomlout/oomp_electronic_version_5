"""ST DS13812 Rev 8, Figs 17–19. 8575850 cap viewed after liner removal."""
PART = "electronic_ic_sensor_time_of_flight_olga_12_stmicroelectronics_vl53l4cdv0dh_1"
PACKAGE = "vl53l4cd_olga12"
BOUNDS = [4.4, 2.4, 1.0]
PAGE = 22
MATERIALS = {
    "substrate": ("plastic", [.033, .105, .046], .43),
    "coating": ("plastic", [.031, .032, .035], .32),
    "termination": ("metal", [.75, .40, .102], .26),
    "optics": ("metal", [.13, .245, .22], .13),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for y in (-.8, .8):
        for x in (-1.6, -.8, 0, .8, 1.6):
            pad = box(x, y, 0, .50, .50, .018)
            if (x, y) == (-1.6, .8):
                pad = pad.union(box(-1.89, .675, 0, .08, .25, .018))
            yield "termination", pad.val()
    for x in (-1.6, 1.6):
        yield "termination", box(x, 0, 0, .50, .50, .018).val()
    yield "substrate", box(0, 0, .018, 4.30, 2.30, .292).val()
    cap = box(0, 0, .31, 4.40, 2.40, .69).edges("|Z").fillet(.045)
    for y in (-1.20, 1.20):
        cap = cap.cut(box(0, y, .30, 1.84, .10, .72))
    # Top rotated 180 degrees from Fig. 17 so TX is nearest upper-left pad 1.
    for x, r in ((-1.465, .20), (1.535, .10)):
        bore = cq.Workplane("XY", origin=(x, 0, .72)).circle(r)
        cap = cap.cut(bore.extrude(.32))
        yield "optics", cq.Workplane("XY", origin=(x, 0, .72)).circle(r).extrude(.18).val()
    yield "coating", cap.edges(">Z").fillet(.012).val()
