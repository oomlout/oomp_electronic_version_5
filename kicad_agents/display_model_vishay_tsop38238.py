"""Vishay 82491 p7, straight leads trimmed as in the KiCad Minicast model."""
PART = "electronic_ic_sensor_infrared_receiver_minicast_3_vishay_tsop38238"
PACKAGE = "tsop38238"
PAGE = 7
BOUNDS = [5.93, 4.8, 13.35]
MARKING = dict(policy="verified_literal", text="V38238", physical_aspect=True,
               maximum_width_mm=3.60, maximum_height_mm=.82, offset_y_mm=.48)
INK = ("plastic", [.55, .52, .46], .54)
MATERIALS = {"coating": ("plastic", [.011, .008, .016], .27),
             "window": ("plastic", [.013, .009, .020], .145),
             "termination": ("metal", [.69, .69, .70], .27)}


def solids():
    import cadquery as cq

    body = cq.Workplane("XY", origin=(0, 0, 3.4)).rect(5, 2.8).extrude(6.95)
    yield "coating", body.edges("|Z").fillet(.13).edges(">Z").fillet(.1).val()
    # Front half cylinder with a spherical crown, optical axis 2.70 below top.
    column = cq.Workplane("XY", origin=(0, -1.4, 3.4)).circle(2).extrude(4.25)
    cap = cq.Workplane("XY", origin=(0, -1.4, 7.65)).sphere(2)
    front = cq.Workplane("XY", origin=(0, -2.9, 7)).box(6, 3, 9)
    yield "window", column.union(cap).intersect(front).val()
    for i in (-1, 0, 1):
        x = i * 2.54
        foot = [(x-.325, -3), (x+.325, -3), (x+.325, .02), (x+.425, .02),
                (x+.425, 1.12), (x+.325, 1.12)]
        if i:
            path = [(2.865, 2.64), (1.62, 2.64), (1.62, 3.4), (.97, 3.4),
                    (.97, 1.99), (2.215, 1.99)]
            bend = [(i*u, z) for u, z in (path if i > 0 else reversed(path))]
        else:
            bend = [(.325, 3.4), (-.325, 3.4)]
        neck = [(x-.325, 1.12), (x-.425, 1.12), (x-.425, .02), (x-.325, .02)]
        lead = (cq.Workplane("XZ", origin=(0, .22, 0)).polyline(foot + bend + neck)
                .close().extrude(.44).edges("|Y").fillet(.045))
        yield "termination", lead.edges("not |Y").fillet(.018).val()
