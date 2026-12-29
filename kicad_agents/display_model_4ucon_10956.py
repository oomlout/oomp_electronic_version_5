"""4UCON 10956 A0. Forty bottom-entry positions without locator pegs."""
PART = "electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_bottom_entry_female_without_posts_4ucon_10956"
PACKAGE = "4ucon_10956"
BOUNDS = [51.2, 7.2, 3.8]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.016, .017, .020], .42),
             "termination": ("metal", [.86, .56, .19], .25)}


def solids():
    import cadquery as cq

    centres = [(round(2.54*(i-9.5), 2), sign*1.27)
               for i in range(20) for sign in (-1, 1)]
    body = (cq.Workplane("XY", origin=(0, 0, 2.05)).box(51.2, 5, 3.5)
            .edges("|Z").fillet(.18))
    body = body.faces(">Z").workplane().pushPoints(centres).rect(1.04, 1.04).cutThruAll()
    yield "coating", body.faces(">Z").edges().chamfer(.09).val()
    for x, y in centres:
        sign = 1 if y > 0 else -1
        profile = [(sign*a, z) for a, z in [(1.57, .29), (1.86, 0), (3.6, 0),
                   (3.6, .20), (1.95, .2), (1.77, .38), (1.77, 2.87),
                   (1.56, 3.08), (1.36, 2.88), (1.57, 2.65)]]
        tail = cq.Workplane("YZ", origin=(x-.25, 0, 0)).polyline(profile).close()
        yield "termination", tail.extrude(.5).edges("|X").fillet(.055).val()
        bridge = cq.Workplane("XY").box(.14, .82, .16).translate((x+.23, y, 2.89))
        yield "termination", bridge.val()
        spring = [(sign*a, z) for a, z in [(.78, 2.91), (.98, 3.03), (1.04, 2.73),
                  (.97, 1.89), (1.07, 1.17), (.85, .85), (.78, 1.15)]]
        yield "termination", cq.Workplane("YZ", origin=(x-.25, 0, 0)).polyline(spring).close().extrude(.50).val()
