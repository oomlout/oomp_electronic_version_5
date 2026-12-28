"""Würth WR-CRD 693043020611, pp. 1-2. Simplified contacts, top card outline."""
PART = "electronic_connector_nano_sim_surface_mount_6_pin_wurth_elektronik_693043020611"
PACKAGE = "wr_crd_nano_sim"
PAGE = 1
BOUNDS = [9.4, 12.5, 1.2]
MATERIALS = {"coating": ("plastic", [.015, .016, .018], .51),
             "shell": ("metal", [.58, .57, .55], .34),
             "termination": ("metal", [.94, .61, .15], .29)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    base = box(0, .45, .04, 9.05, 11.60, .24)
    lid = box(0, 0, 1.08, 9.4, 12.50, .12)
    for y, r in ((-7.50, 3.70), (8.90, 4.)):
        lid = lid.cut(cq.Workplane("XY", origin=(0, y, 1.)).circle(r).extrude(.4))
    slot = cq.Workplane("XY", origin=(-3.44, -2., 1.)).slot2D(5.2, .74, 90)
    lid = lid.cut(slot.extrude(.3))
    shape = [(-.78, 2.20), (-.18, 1.60), (.78, 1.60), (.78, 3.8), (-.78, 3.8)]
    stamp = cq.Workplane("XY", origin=(0, 0, 1.16)).polyline(shape).close()
    lid = lid.cut(stamp.extrude(.10))
    yield "shell", lid.edges(">Z").fillet(.015).val()
    for side in (-1, 1):
        yield "shell", box(4.61*side, 0, .10, .18, 12.5, .98).val()
        yield "coating", box(4.38*side, .4, .28, .28, 11.7, .80).val()
        for y in (-5.35, .17, 5.7):
            yield "shell", box(side*4.55, y, 0, .30, 1., .10).val()
    for x in (-2.54, 0, 2.54):
        for y in (-2.1, 4.95):
            base = base.cut(box(x, y, 0, 1.58, 2.6, .4))
            spring = cq.Workplane("YZ", origin=(x-.28, y, 0))
            profile = [(-1.3, .12), (.6, .36), (1.28, .22), (1.28, .30), (.6, .45), (-1.3, .20)]
            yield "termination", spring.polyline(profile).close().extrude(.56).val()
    yield "coating", base.val()
    for i in range(6):
        yield "termination", box((i-2.5)*1.27, -5.8, 0, .30, .90, .12).val()
