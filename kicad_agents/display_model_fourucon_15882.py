"""4UCON 15882 Rev A1. Empty socket, mouth to +Y, dimensions in mm."""
PART = "electronic_connector_micro_sd_surface_mount_8_pin_push_push_card_detect_4ucon_technology_15882"
PACKAGE = "4ucon_15882"
PAGE = 1
BOUNDS = [14.05, 15.25, 1.85]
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

    # LCP bed and rear stop. Relief slots let the contact tails reach the PCB.
    bed = box(0, -.05, .11, 13.70, 15.15, .25)
    for i in range(8):
        x = -1.925 + 1.1*i
        bed = bed.cut(box(x, 1.35, 0, .82, 5.55, .6))
        tail = 2.875 if i == 1 else 3.275 if i in (3, 5) else 3.075
        yield "termination", box(x, tail, 0, .43, 1.4, .12).val()
        finger = [(tail, .12), (tail-.35, .12), (tail-.88, .43),
                  (-.83, .77), (-1.15, .61), (-1.15, .50), (-.80, .66),
                  (tail-.90, .32), (tail-.37, .015), (tail, .015)]
        yield "pin_indicator", cq.Workplane("YZ", origin=(x-.19, 0, 0)).polyline(finger).close().extrude(.38).val()
    yield "ceramic", bed.val()
    yield "ceramic", box(0, -7.28, .36, 13.64, .69, 1.32).val()
    yield "ceramic", box(-5.61, .25, .36, 2.36, 14.1, 1.32).edges("|Z").fillet(.11).val()
    yield "ceramic", box(6.53, .22, .36, .53, 14.4, 1.32).val()
    for x in (-.725, 4.975):
        yield "termination", box(x, -7.1, 0, 1.2, 1.05, .12).val()

    # Stamped lid, curved card access, split windows and cantilever slots.
    lid = box(0, 0, 1.70, 14.05, 15.25, .15)
    lid = lid.cut(cq.Workplane("XY", origin=(.90, 23.44, 1.5)).circle(16.7).extrude(.6))
    for x in (-3.86, 1.86):
        slot = box(x, -3.34, 1.5, 1.73, 7.92, .6).edges("|Z").fillet(.13)
        lid = lid.cut(slot)
        arm = [(-7.23, 1.85), (-5.1, 1.82), (.41, 1.59), (.41, 1.45),
               (-5.1, 1.68), (-7.23, 1.70)]
        spring = cq.Workplane("YZ", origin=(x-.69, 0, 0)).polyline(arm).close().extrude(1.38)
        yield "coating", spring.edges("|X").fillet(.034).val()
    for x in (-.275, 4.025):
        lid = lid.cut(box(x, 3.08, 1.55, 3.94, 1.88, .5).edges("|Z").fillet(.17))
    lid = lid.cut(box(-5.55, 2.40, 1.56, 1.25, 4.69, .45).edges("|Z").fillet(.08))
    yield "coating", lid.edges(">Z").fillet(.022).val()
    yield "termination", box(-5.54, 2.64, 1.42, .61, 3.75, .11).val()
    for side in (-1, 1):
        wall = box(side*6.95, 0, .12, .15, 15.25, 1.58)
        for y in (-5.47, -1.94, 3.60):
            wall = wall.cut(box(side*6.95, y, .51, .6, 1.99, .62).edges("|X").fillet(.10))
        yield "coating", wall.val()
        yield "pin_indicator", box(side*6.575, 6.925 if side < 0 else 5.925, 0, .9, 1.4, .12).val()
