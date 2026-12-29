"""ZTE V3 design manual figs 7-1 to 7-4. Approximate shield and RF sockets."""
PART = "electronic_module_cellular_gsm_gprs_gps_zte_mg2639_v3"
PACKAGE = "mg2639_v3"
BOUNDS = [25., 30., 3.]
PAGE = 44
MARKING = dict(policy="verified_literal", text="MG2639_V3", rotation_degrees=90,
               physical_aspect=True, maximum_width_mm=9.6, maximum_height_mm=1.55,
               offset_x_mm=-8.75, offset_y_mm=3.3)
INK = ("plastic", [.016, .016, .017], .45)
MATERIALS = {
    "carrier": ("plastic", [.021, .091, .043], .46),
    "termination": ("metal", [.86, .55, .15], .30),
    "shield": ("metal", [.51, .49, .45], .32),
    "coating": ("plastic", [.55, .53, .46], .49),
    "socket": ("plastic", [.015, .014, .016], .35),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    edges = [(8 - i*1.5, 15, 0, -1) for i in range(14)]
    edges += [(-12.5, 9.5 - i*1.5, 1, 0) for i in range(14)]
    edges += [(-11.5 + i*1.5, -15, 0, 1) for i in range(16)]
    edges += [(12.5, -10.55 + i*1.5, -1, 0) for i in range(16)]
    board = box(0, 0, .025, 25, 30, .875)
    cutter = cq.Workplane("XY", origin=(0, 0, -.1)).pushPoints(
        [(x, y) for x, y, _, _ in edges]).circle(.44).extrude(1.2, combine=False)
    yield "carrier", board.cut(cutter).val()
    for x, y, dx, dy in edges:
        bore = cq.Workplane("XY", origin=(x, y, -.1))
        land = box(x+dx*.75, y+dy*.75, 0, 1.1+.4*abs(dx), 1.1+.4*abs(dy), .025)
        land = land.union(box(x+dx*.35, y+dy*.35, .9, 1.1-.4*abs(dx), 1.1-.4*abs(dy), .025))
        barrel = bore.circle(.44).extrude(1.2).intersect(box(x+dx*.5, y+dy*.5, 0, 1, 1, .925))
        yield "termination", land.union(barrel).cut(bore.circle(.40).extrude(1.2)).val()
    for x in (-9.55, 9.55):
        yield "socket", box(x, 12.28, .9, 3.04, 3.22, .55).val()
        centre = cq.Workplane("XY", origin=(x, 12.28, 1.45))
        yield "shield", centre.circle(1.05).circle(.87).extrude(1.04).val()
        yield "termination", centre.circle(.22).extrude(.87).val()
    for z, h, inset, role in ((.90, 2.04, 0, "shield"), (2.94, .06, .27, "coating")):
        x, y, neck, step = 11.2-inset, 13.7-inset, 6.9-inset, 9-inset
        outline = [(-x, -y), (x, -y), (x, step), (neck, step), (neck, y),
                   (-neck, y), (-neck, step), (-x, step)]
        part = cq.Workplane("XY", origin=(0, 0, z)).polyline(outline).close().extrude(h)
        yield role, part.edges("|Z").fillet(.23).edges(">Z").fillet(min(.15, h/3)).val()
