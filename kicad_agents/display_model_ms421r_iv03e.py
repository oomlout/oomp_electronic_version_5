"""Seiko MS421R IV03E. Upper-right positive strap in top view."""
PART = "electronic_battery_coin_cell_4_8_mm_seiko_instruments_ms421r_iv03e"
PACKAGE = "ms421r_iv03e"
PAGE = 2
BOUNDS = [4.8, 4.8, 2.46]
MATERIALS = {
    "can": ("metal", [.61, .60, .59], .26),
    "termination": ("metal", [.74, .74, .73], .35),
    "weld": ("metal", [.29, .27, .26], .42),
    "gasket": ("plastic", [.048, .050, .055], .41),
}


def solids():
    import cadquery as cq

    def disc(z, radius, h):
        return cq.Workplane("XY", origin=(0, 0, z)).circle(radius).extrude(h)

    yield "can", disc(.26, 2.40, 2.10).edges().fillet(.16).val()
    yield "gasket", disc(.18, 2.04, .10).val()
    yield "can", disc(.10, 1.83, .08).val()
    # Negative tab folded under cell. Positive tab bridges over the top.
    neg = [(-1.1, -2.4), (2.4, -2.4), (2.4, -1.4), (.65, .35), (-1.1, .35)]
    yield "termination", cq.Workplane("XY").polyline(neg).close().extrude(.1).val()
    top = cq.Workplane("XY", origin=(.30, 0, 2.36)).box(4.4, 1.78, .1, centered=(True, True, False))
    top = top.edges("|Z").fillet(.15)
    for x, y in [(-.93, -.49), (-.93, .49), (.55, 0)]:
        dent = cq.Workplane("XY", origin=(x, y, 2.427)).circle(.21).extrude(.05)
        top = top.cut(dent)
        yield "weld", dent.val().rotate((0, 0, 0), (0, 0, 1), 45).translate((0, 0, -.025))
    side = cq.Workplane("XY", origin=(2.45, 0, .05)).box(.1, 1.78, 2.36, centered=(True, True, False))
    yield "termination", top.union(side).val().rotate((0, 0, 0), (0, 0, 1), 45)
    foot = [(1.0, 2.4), (2.4, 1.0), (2.4, 2.4)]
    yield "termination", cq.Workplane("XY").polyline(foot).close().extrude(.1).val()
