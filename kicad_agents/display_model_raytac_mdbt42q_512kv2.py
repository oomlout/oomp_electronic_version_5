"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_module_bluetooth_low_energy_nrf52832_raytac_mdbt42q_512kv2"
PACKAGE = "raytac_mdbt42q_512kv2"
BOUNDS = [16, 10, 2.2]
PAGE = 17
MARKING = {'policy': 'verified_literal', 'text': 'Raytac Corporation\nFCC ID: SH6MDBT42Q\nIC: 8017A-MDBT42Q\nCMIIT ID: 2016DJ4571\nModel No.: MDBT42Q', 'physical_aspect': True, 'maximum_width_mm': 9.1, 'maximum_height_mm': 5.25, 'offset_x_mm': 1.32, 'offset_y_mm': 0.55}
INK = ('plastic', [0.92, 0.91, 0.9], 0.39)
MATERIALS = {
    'pcb': ('plastic', [0.008, 0.119, 0.28], 0.4),
    'coating': ('metal', [0.47, 0.465, 0.45], 0.38),
    'termination': ('metal', [0.94, 0.61, 0.185], 0.245),
    'ceramic': ('plastic', [0.92, 0.91, 0.9], 0.39),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    yield "pcb", box(0, 0, .03, 16, 10, .77).val()
    yield "coating", box(1.32, 0, .8, 11.58, 8.15, 1.4).edges().fillet(.14).val()
    yield "ceramic", box(-6.86, 0, .8, 1, 8, .82).edges().fillet(.07).val()
    for y in (-3.76, 3.76):
        yield "termination", box(-6.86, y, .8, 1.02, .49, .835).val()
    for sign, start, count in ((-1, -.8, 10), (1, -2.9, 14)):
        for x in [-3.8]+[start+.7*i for i in range(count)]:
            w = .8 if x == -3.8 else .4
            yield "termination", box(x, sign*4.45, 0, w, 1.10, .03).val()
            yield "termination", box(x, sign*4.8, .03, w, .40, .79).val()
    for i in range(-6, 7):
        yield "termination", box(7.45, i*.7, 0, 1.1, .4, .03).val()
        yield "termination", box(7.8, i*.7, .03, .4, .4, .79).val()
    for x in (-3.25, -1.85):
        yield "termination", box(x, 2.9, 0, .4, 1, .03).val()
