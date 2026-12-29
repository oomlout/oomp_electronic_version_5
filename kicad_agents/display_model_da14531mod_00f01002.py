"""Dialog SmartBond module, antenna up, J1 upper left (figures 3–5)."""
PART = "electronic_module_bluetooth_low_energy_renesas_da14531mod_00f01002"
PACKAGE = "da14531mod_00f01002"
BOUNDS = [12.5, 14.5, 2.8]
PAGE = 14
MARKING = dict(policy="verified_literal", text="DA14531MOD-00F0100",
               physical_aspect=True, maximum_width_mm=7.5, maximum_height_mm=.62, offset_y_mm=-2.56)
INK = ("plastic", [.02, .021, .023], .49)
MATERIALS = {"carrier": ("plastic", [.017, .108, .042], .43),
             "coating": ("metal", [.56, .53, .48], .37),
             "termination": ("metal", [.82, .53, .17], .31)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    board = box(0, 0, .025, 12.5, 14.5, .775)
    edges = [(s * 6.25, 1. - 1.5 * i, -s, 0) for s in (-1, 1) for i in range(5)]
    edges += [(-3.75 + 1.5 * i, -7.25, 0, 1) for i in range(6)]
    for x, y, dx, dy in edges:
        bore = cq.Workplane("XY", origin=(x, y, -.1))
        board = board.cut(bore.circle(.31).extrude(1.))
        land = box(x + dx*.75, y + dy*.75, 0, 1 + .5*abs(dx), 1 + .5*abs(dy), .025)
        land = land.union(box(x + dx*.25, y + dy*.25, .8, 1 - .5*abs(dx), 1 - .5*abs(dy), .025))
        barrel = bore.circle(.31).extrude(1.).intersect(box(x + dx*.5, y + dy*.5, 0, 1, 1, .825))
        yield "termination", land.union(barrel).cut(bore.circle(.275).extrude(1.)).val()
    yield "carrier", board.val()
    cover = box(0, -1.75, .8, 10.30, 8.9, 2.0).edges("|Z").fillet(.23).edges(">Z").fillet(.16)
    yield "coating", cover.val()
