"""Infineon TLV493D-A1B6, PG-TSOP-6-6-5, Rev. 1.1 Fig. 13."""
PART = "electronic_ic_sensor_magnetometer_3_axis_tsop_6_infineon_tlv493da1b6htsa2"
PACKAGE = "pg_tsop_6_6_5"
BOUNDS = [2.5, 2.9, 1.1]
PAGE = 5
MARKING = dict(policy="verified_literal", text="VA", physical_aspect=True,
               maximum_width_mm=1.16, maximum_height_mm=.53, rotation_degrees=270)
INK = ("plastic", [.48, .46, .43], .47)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
}


def solids():
    import cadquery as cq

    body = (cq.Workplane("XY", origin=(0, 0, .05)).rect(1.46, 2.76)
            .workplane(offset=.48).rect(1.6, 2.9)
            .workplane(offset=.15).rect(1.6, 2.9)
            .workplane(offset=.42).rect(1.48, 2.78).loft(ruled=True))
    dot = cq.Workplane("XY", origin=(-.41, .99, 1.06)).circle(.105).extrude(.06)
    yield "coating", body.cut(dot).val()

    for sign in (-1, 1):
        # Bent strip, 0.25 mm foot. Radii and draft are illustrative.
        path = [(sign*x, z) for x, z in (
            (.80, .68), (1.013, .68), (.956, .15), (1.25, .15),
            (1.25, 0), (.789, 0), (.846, .53), (.80, .53))]
        for y in (-.95, 0, .95):
            lead = cq.Workplane("XZ", origin=(0, y+.175, 0)).polyline(path).close().extrude(.35)
            yield "termination", lead.edges("|Y").fillet(.018).val()
