"""Samtec SS4 revision S, sheets 1–3. Pin 1 at negative X and Y."""
PART = "electronic_connector_ss4_0_4_mm_pitch_surface_mount_20_pin_socket_3_5_mm_samtec_ss4_10_3_50_l_d_k_tr"
PACKAGE = "samtec_ss4_10_3_50"
PAGE = 2
BOUNDS = [7.54, 5., 4.]
MATERIALS = {"coating": ("plastic", [.035, .036, .039], .44),
             "termination": ("metal", [.67, .66, .63], .31),
             "spring": ("metal", [.97, .61, .16], .27),
             "film": ("plastic", [.87, .36, .021], .34)}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    yield "coating", block(0., 0., .49, 5.46, 4.35, .74).edges("|Z").fillet(.08).val()
    for side in (-1, 1):
        # Recessed side rails and unequal end keys.
        rail = block(0., 1.82*side, 2.13, 5.46, .71, 2.54)
        rail = rail.cut(block(0., 1.82*side, 3.43, 1., .85, .66))
        yield "coating", rail.edges("|Z").fillet(.045).val()
        end = block(2.32*side, 0., 2.12, .82, 2.93, 2.52)
        yield "coating", end.val()
        key = block(3.145*side, 0., 2.195, .83, 2.35, 3.61)
        key = key.cut(block(2.96*side, 0., 3.84, .75, 1.41, 1.2))
        yield "coating", key.edges("|Z").fillet(.075).val()
        for i in range(10):
            x = (i-4.5)*.4
            # Bent tin SMT tail with the selective gold spring inside.
            path = [(1.33, .15), (1.33, .02), (2.43, 0.), (2.50, .07),
                    (2.50, .89), (2.36, .89), (2.36, .15)]
            tail = (cq.Workplane("YZ", origin=(x-.075, 0., 0.))
                    .polyline([(side*y, z) for y, z in path]).close().extrude(.15))
            yield "termination", tail.val()
            path = [(1.47, .86), (1.30, .86), (.58, 2.86), (.68, 3.35),
                    (.82, 3.35), (.73, 2.87)]
            contact = (cq.Workplane("YZ", origin=(x-.075, 0., 0.))
                       .polyline([(side*y, z) for y, z in path]).close().extrude(.15))
            yield "spring", contact.val()
    yield "coating", block(-3.77, 0., 2.195, .42, 1., 3.61).edges("|Z").fillet(.12).val()
    yield "film", cq.Workplane("XY", origin=(.21, 0., 3.4)).circle(1.75).extrude(.08).val()
