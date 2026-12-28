"""Chang Hong SMA-02-89-TGG Rev A. Coax axis along Y. Thread crests illustrated."""
PART = "electronic_connector_rp_sma_edge_mount_sparkfun_wrl_00592"
PACKAGE = "rp_sma_edge"
PAGE = 1
BOUNDS = [7.93, 11.9, 7.93]
MATERIALS = {"shell": ("metal", [.92, .60, .17], .27),
             "insulator": ("plastic", [.91, .89, .8], .39),
             "termination": ("metal", [.96, .63, .18], .22)}


def solids():
    import cadquery as cq

    def cylinder(y, r, d):
        return cq.Workplane("XZ", origin=(0, y, 3.965)).circle(r).extrude(-d)

    # First 0.50 of the male centre projects beyond the shell (estimate).
    shell = cylinder(.50, 2.71, 6.30).union(cylinder(6.80, 3.965, 1.20))
    pitch = 25.4 / 36
    for i in range(6):
        y = 1.34 + i * pitch
        ring = (cq.Workplane("XY").polyline([(2.69, y), (3.175, y+.26),
                 (3.175, y+.33), (2.69, y+.59)]).close()
                .revolve(360, (0, 0), (0, 1)).translate((0, 0, 3.965)))
        shell = shell.union(ring)
    # Quarter the flange to preserve all four extrema during tessellation.
    shell = shell.cut(cylinder(.4, 2.03, 7.7))
    for x in (-2, 2):
        for z in (-2, 2):
            quadrant = cq.Workplane("XY", origin=(x, 4, 3.965 + z)).box(4, 9, 4)
            yield "shell", shell.intersect(quadrant).val()
    yield "insulator", cylinder(2.1, 2.03, 5.90).cut(cylinder(2., .635, 6.1)).val()
    tip = cylinder(0, .45, 2.1).edges("<Y").chamfer(.16)
    yield "termination", tip.union(cylinder(2.1, .635, 9.65)).val()
    for x in (-2.54, 2.54):
        for z, h in ((3.965, 1.02), (1.215, 1.80)):
            tab = cq.Workplane("XY", origin=(x, 9.95, z)).box(1.02, 3.9, h)
            yield "shell", tab.intersect(cylinder(8, 3.965, 3.90)).edges(">Y").chamfer(.045).val()
