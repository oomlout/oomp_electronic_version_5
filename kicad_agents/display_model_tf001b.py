"""SOFNG TF-001B empty socket. Mouth toward model −Y. Dimensions p. 1."""
PART = "electronic_connector_micro_sd_surface_mount_8_pin_push_push_card_detect_sofng_tf_001b"
PACKAGE = "tf001b"
PAGE = 1
BOUNDS = [14.05, 15.25, 1.9]
MATERIALS = {
    "ceramic": ("plastic", [.015, .015, .017], .39),
    "coating": ("metal", [.51, .52, .50], .32),
    "termination": ("metal", [.63, .61, .54], .32),
    "pin_indicator": ("metal", [.83, .53, .17], .29),
}


def _back_view():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Thermoplastic bed and rear stop. Relief slots let the contact tails reach the PCB.
    bed = box(0, -.55, .11, 13.64, 14.10, .25)
    for i in range(8):
        x = -2.18 + 1.1*i
        bed = bed.cut(box(x, 1.35, 0, .82, 5.55, .6))
        tail = 2.515 if i == 1 else 3.075 if i in (3, 5) else 2.795
        yield "termination", box(x, tail, 0, .43, 1.4, .12).val()
        finger = [(tail, .12), (tail-.35, .12), (tail-.88, .43),
                  (-.83, .77), (-1.15, .61), (-1.15, .50), (-.80, .66),
                  (tail-.90, .32), (tail-.37, .015), (tail, .015)]
        yield "pin_indicator", cq.Workplane("YZ", origin=(x-.19, 0, 0)).polyline(finger).close().extrude(.38).val()
    yield "ceramic", bed.val()
    yield "ceramic", box(0, -7.25, .36, 13.64, .69, 1.32).val()
    yield "ceramic", box(-5.61, 0, .36, 2.36, 14.1, 1.32).edges("|Z").fillet(.11).val()
    yield "ceramic", box(6.53, -.44, .36, .53, 13.95, 1.32).val()
    for x in (-.5, 5.25):
        yield "termination", box(x, -7.3, 0, 1.2, .60, .12).val()


    lid = box(0, -.525, 1.75, 14.05, 14.2, .15)
    lid = lid.union(box(-5.52, 7.1, 1.75, 3.01, 1.05, .15))
    for x in (-.55, 4.08):
        lid = lid.cut(box(x, 3.03, 1.68, 4.05, 1.8, .5).edges("|Z").fillet(.18))
        for dx in (-1.03, 1.03):
            lid = lid.cut(box(x+dx, -4.44, 1.6, .46, 6.6, .5).edges("|Z").fillet(.19))
    lid = lid.cut(box(-3.15, -2.6, 1.6, .48, 2.7, .5).edges("|Z").fillet(.21))
    lid = lid.cut(box(-5.65, 2.12, 1.6, 2.12, 6.14, .5).edges("|Z").fillet(.18))
    yield "coating", lid.edges(">Z").fillet(.018).val()
    yield "termination", box(-5.65, 2.5, 1.33, .89, 5.36, .18).val()
    for side in (-1, 1):
        wall = box(side*6.95, 0 if side < 0 else -.525, .12, .15, 15.25 if side < 0 else 14.2, 1.63)
        for y in (-5.5, -.81, 4.18):
            wall = wall.cut(box(side*6.95, y, .45, .48, 1.93, .69).edges("|X").fillet(.08))
        yield "coating", wall.val()
        yield "termination", box(side*6.7, 6.9 if side < 0 else 5.9, 0, .60, 1.30, .12).val()


def solids():
    for material, shape in _back_view():
        yield material, shape.rotate((0, 0, 0), (0, 0, 1), 180)
