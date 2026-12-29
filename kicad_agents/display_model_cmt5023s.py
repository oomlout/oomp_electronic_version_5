"""CMT-5023S-SMT-TR top emission sounder, CUI Devices p.2."""
PART = "electronic_buzzer_magnetic_passive_surface_mount_5_mm_4000_hz_same_sky_cmt_5023s_smt_tr"
PACKAGE = "cmt_5023s"
PAGE = 2
BOUNDS = [5., 5., 2.]
MATERIALS = {"coating": ("plastic", [.029, .028, .031], .62),
             "termination": ("metal", [.64, .62, .56], .34),
             "diaphragm": ("metal", [.072, .066, .069], .42),
             "indicator": ("plastic", [.52, .50, .47], .48)}


def solids():
    import cadquery as cq

    outline = [(-2.5, -2.5), (2.5, -2.5), (2.5, 1.5), (1.5, 2.5), (-2.5, 2.5)]
    case = (cq.Workplane("XY", origin=(0, 0, .09)).polyline(outline).close()
            .extrude(1.65).edges("|Z").fillet(.065))
    for x, y in ((-1, 1), (-1, -1), (1, -1)):
        ledge = cq.Workplane("XY", origin=(x * 2.5, y * 1.75, .85)).box(.4, 1.05, 2.)
        case = case.cut(ledge)
        tail = cq.Workplane("XY", origin=(x * 1.75, y * 1.75, .05)).box(1.5, .8, .1)
        side = cq.Workplane("XY", origin=(x * 2.4, y * 1.75, .44)).box(.20, .8, .88)
        yield "termination", tail.union(side).edges("|Y").fillet(.04).val()
    cap = (cq.Workplane("XY", origin=(0, 0, 1.74)).polyline(outline).close()
           .extrude(.26).edges().fillet(.04))
    port = cq.Workplane("XY", origin=(0, 0, .85)).circle(.4).extrude(1.2)
    dot = cq.Workplane("XY", origin=(-1.62, -1.65, 1.98)).circle(.21).extrude(.02)
    yield "coating", case.cut(port).val()
    yield "coating", cap.cut(port).cut(dot).val()
    yield "diaphragm", cq.Workplane("XY", origin=(0, 0, .86)).circle(.39).extrude(.06).val()
    yield "indicator", dot.val()
