"""C&K PTS 815 SJG. Top view, common row 1 at +Y. Dimensions in mm."""
PART = "electronic_switch_tactile_surface_mount_ck_pts815sjg250smtrlfs"
PACKAGE = "ck_pts815sjg250"
PAGE = 2
BOUNDS = [4.6, 3.2, 2.5]
MATERIALS = {
    "ceramic": ("plastic", [.74, .63, .46], .45),
    "coating": ("plastic", [.028, .027, .035], .42),
    "termination": ("metal", [.70, .69, .65], .28),
    "lid": ("metal", [.45, .46, .48], .36),
}


def solids():
    import cadquery as cq

    def slab(w, d, z, h, radius):
        return (cq.Workplane("XY", origin=(0, 0, z)).box(w, d, h, centered=(True, True, False))
                .edges("|Z").fillet(radius))

    body = slab(4.2, 3.2, .13, 1.42, .14)
    cover = slab(4.16, 3.16, 1.55, .14, .14)
    cover = cover.cut(slab(3.24, 2.46, 1.51, .24, 1.22))
    button = slab(3., 2.2, 1.55, .95, 1.09).edges(">Z").fillet(.065)
    yield "coating", button.val()
    for sx in (-1, 1):
        for sy in (-1, 1):
            # Staked plastic retaining pads in the four corners of the lid.
            pos = (sx*1.67, sy*1.19, 0)
            cover = cover.cut(slab(.88, .88, 1.51, .24, .4).translate(pos))
            post = slab(.82, .82, 1.55, .40, .37).edges(">Z").fillet(.055)
            yield "ceramic", post.translate(pos).val()
            profile = [(sx*x, z) for x, z in [(1.56, 0), (2.21, 0), (2.30, .09),
                       (2.30, .58), (2.1, .58), (2.1, .13), (1.56, .13)]]
            leg = (cq.Workplane("XZ", origin=(0, sy*1.075+.275, 0))
                   .polyline(profile).close().extrude(.55).edges("|Y").fillet(.035))
            yield "termination", leg.val()
    for x, r in ((-1.25, .16), (0, .36), (1.25, .16)):
        body = body.cut(cq.Workplane("XY").center(x, 0).circle(r).extrude(.25))
    yield "ceramic", body.val()
    yield "lid", cover.val()
