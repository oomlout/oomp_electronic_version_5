"""3M TS-2197-02 sheet 2. Empty push-push socket, mouth at +Y."""
PART = "electronic_connector_micro_sd_surface_mount_8_pin_push_push_card_detect_3m_2908_05wb_mg"
PACKAGE = "3m_2908_05wb_mg"
PAGE = 2
BOUNDS = [14.0, 15.2, 1.85]
MARKING = dict(policy="illustrative_literal", text="3M", physical_aspect=True,
               maximum_width_mm=2.42, maximum_height_mm=1.16,
               offset_x_mm=5.25, offset_y_mm=-1.42, rotation_degrees=270)
INK = ("metal", [.29, .29, .27], .43)
MATERIALS = {
    "ceramic": ("plastic", [.015, .015, .017], .39),
    "coating": ("metal", [.51, .52, .50], .32),
    "termination": ("metal", [.63, .61, .54], .32),
    "pin_indicator": ("metal", [.83, .53, .17], .29),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Thermoplastic bed and rear stop. Relief slots let the contact tails reach the PCB.
    bed = box(0, -.55, .11, 13.64, 14.10, .25)
    for i in range(8):
        x = -1.94 + 1.1*i
        bed = bed.cut(box(x, 1.35, 0, .82, 5.55, .6))
        tail = 2.65 if i == 1 else 3.25 if i in (3, 5) else 3.05
        yield "termination", box(x, tail, 0, .43, 1.4, .12).val()
        finger = [(tail, .12), (tail-.35, .12), (tail-.88, .43),
                  (-.83, .77), (-1.15, .61), (-1.15, .50), (-.80, .66),
                  (tail-.90, .32), (tail-.37, .015), (tail, .015)]
        yield "pin_indicator", cq.Workplane("YZ", origin=(x-.19, 0, 0)).polyline(finger).close().extrude(.38).val()
    yield "ceramic", bed.val()
    yield "ceramic", box(0, -7.25, .36, 13.64, .69, 1.32).val()
    yield "ceramic", box(-5.61, 0, .36, 2.36, 14.1, 1.32).edges("|Z").fillet(.11).val()
    yield "ceramic", box(6.53, -.44, .36, .53, 13.95, 1.32).val()
    for x in (-.75, 4.95):
        yield "termination", box(x, -7.3, 0, 1.2, .60, .12).val()

    lid = box(0, -.5, 1.70, 14., 14.2, .15)
    lid = lid.union(box(-5.84, 7.10, 1.70, 2.32, 1., .15))
    window = [(-2.24, 4.65), (6.12, 4.65), (6.12, 2.28),
              (4.95, 1.12), (-.97, 1.12), (-2.24, 2.39)]
    opening = cq.Workplane("XY", origin=(0, 0, 1.55)).polyline(window).close().extrude(.5)
    lid = lid.cut(opening.edges("|Z").fillet(.27))
    for x in (-.55, 4.36):
        finger = [(4.7, 1.85), (3.9, 1.85), (1.99, 1.64),
                  (1.99, 1.5), (3.9, 1.70), (4.7, 1.70)]
        arm = cq.Workplane("YZ", origin=(x-.23, 0, 0)).polyline(finger).close().extrude(.46)
        yield "coating", arm.edges("|X").fillet(.055).val()
    for x, y, w, d in [(-4.17, -4.1, .49, 3.97), (-5.25, 2.91, 2.04, 5.15)]:
        lid = lid.cut(box(x, y, 1.51, w, d, .52).edges("|Z").fillet(.19))
    yield "coating", lid.edges(">Z").fillet(.018).val()
    yield "termination", box(-5.25, 2.51, 1.35, .89, 4.04, .18).val()
    for side in (-1, 1):
        wall = box(side*6.925, 0 if side < 0 else -.5, .12, .15, 15.2 if side < 0 else 14.2, 1.58)
        for y in (-5.5, -.81, 4.18):
            wall = wall.cut(box(side*6.925, y, .45, .48, 1.93, .69).edges("|X").fillet(.08))
        yield "coating", wall.val()
        yield "pin_indicator", box(side*6.7, 6.95 if side < 0 else 5.95, 0, .60, 1.30, .12).val()
