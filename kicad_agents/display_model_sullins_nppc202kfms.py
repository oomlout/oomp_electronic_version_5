"""Sullins KFM surface-mount socket, no guide posts."""
PART = "electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_top_entry_female_without_posts_sullins_nppc202kfms_rc"
PACKAGE = "sullins_nppc202kfms"
BOUNDS = [51.3, 6.85, 7.1]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.018, .019, .022], .38),
             "termination": ("metal", [.90, .57, .18], .27)}


def solids():
    import cadquery as cq

    centres = [(2.54*(i-9.5), y) for i in range(20) for y in (-1.27, 1.27)]
    body = cq.Workplane("XY", origin=(0, 0, 3.75)).box(51.30, 5., 6.70).edges("|Z").fillet(.38)
    body = body.faces(">Z").workplane().pushPoints(centres).rect(1.02, 1.02).cutBlind(-6.05)
    yield "coating", body.faces(">Z").edges().chamfer(.27).val()
    for x, y in centres:
        side = 1 if y > 0 else -1
        edge = [(side*a, b) for a, b in [(1.35, .4), (1.75, 0), (3.425, 0),
                (3.425, .23), (1.85, .23), (1.57, .51), (1.57, .6), (1.35, .6)]]
        tail = cq.Workplane("YZ", origin=(x-.32, 0, 0)).polyline(edge).close().extrude(.64)
        yield "termination", tail.edges("|X").fillet(.04).val()
        for sign in (-1, 1):
            spring = cq.Workplane("XY", origin=(x, y+sign*.41, 3.42)).box(.63, .18, 4.74)
            yield "termination", spring.edges("|X").fillet(.055).val()
