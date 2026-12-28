"""Keystone K75 p. 61. Compact silver-plated folded probe loop."""
PART = "electronic_connector_test_point_surface_mount_compact_silver_plated_keystone_electronics_5016"
PACKAGE = "keystone_5016"
BOUNDS = [3.8, 2.8, 2.3]
PAGE = 1
MATERIALS = {"termination": ("metal", [.91, .89, .84], .235)}


def solids():
    import cadquery as cq

    # 0.38 mm stock bent around the opening, with the seam at the bottom right.
    def profile(w, h, depth, r):
        return (cq.Workplane("XY", origin=(0, 0, 1.15)).box(w, depth, h)
                .edges("|Y").fillet(r))

    loop = profile(3.8, 2.30, 1., .49).cut(profile(3.04, 1.54, 1.2, .11))
    foot = cq.Workplane("XY", origin=(0, 0, .19)).box(2.82, 2.8, .38)
    foot = foot.edges("|Z").fillet(.075)
    slit = cq.Workplane("XY", origin=(1.388, 0, .19)).box(.044, 1.01, .40)
    yield "termination", loop.union(foot).cut(slit).val()
