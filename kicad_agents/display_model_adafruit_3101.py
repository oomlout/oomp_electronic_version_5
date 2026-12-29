"""Adafruit 3101. Outline per C4817-001. PCB at z=3.85."""
PART = "electronic_switch_tactile_through_hole_8_mm_soft_adafruit_3101"
PACKAGE = "soft_tactile_8mm"
MPN = "3101"
REVIEWED_FOOTPRINT = "OOMP_Custom:" + PART
ONLINE_DRAWING = "https://cdn-shop.adafruit.com/product-files/3101/C4817-001+datasheet.png"
BOUNDS = [9.4, 7.8, 9.35]
MATERIALS = {"housing": ("plastic", [.026, .024, .025], .36),
             "cap": ("plastic", [.73, .75, .78], .52),
             "termination": ("metal", [.75, .74, .71], .22)}


def solids():
    import cadquery as cq

    base = (cq.Workplane("XY", origin=(0, 0, 5.35)).box(7.8, 7.8, 3.)
            .edges("|Z").fillet(.27).edges(">Z").fillet(.055))
    base = base.cut(cq.Workplane("XY", origin=(0, 0, 6.2)).circle(3.59).extrude(1.))
    base = base.cut(cq.Workplane("XY", origin=(0, 0, 3.85)).box(5., 8., .56))
    for angle in (45, 135, 225, 315):
        web = (cq.Workplane("XY", origin=(3.34, 0, 6.69)).box(.87, .76, .32)
               .rotate((0, 0, 0), (0, 0, 1), angle))
        base = base.union(web)
    yield "housing", base.val()
    cap = cq.Workplane("XY", origin=(0, 0, 6.2)).circle(3.5).extrude(.31)
    cap = cap.union(cq.Solid.makeCone(2.96, 1.75, 1.74, (0, 0, 6.51)))
    cap = cap.union(cq.Workplane("XY", origin=(0, 0, 8.25)).circle(1.75).extrude(1.1))
    yield "cap", cap.edges(">Z").fillet(.14).val()
    outline = [(3.78, 4.99), (4.28, 4.99), (4.4, 4.81), (4.4, 2.88),
               (4.7, 1.7), (4.15, .72), (4.15, 0.), (3.85, 0.), (3.85, .8),
               (4.38, 1.75), (4.1, 2.84), (4.1, 4.69), (3.78, 4.69)]
    for y in (-2.25, 2.25):
        lead = cq.Workplane("XZ", origin=(0, y + .35, 0)).polyline(outline).close().extrude(.7)
        yield "termination", lead.val()
        yield "termination", lead.val().mirror("YZ")
