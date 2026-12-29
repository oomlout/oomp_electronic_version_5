"""ST PowerSO20 MO-166 with exposed slug, nominal span and maximum height."""
PART = "electronic_ic_driver_dual_h_bridge_motor_powerso_20_stmicroelectronics_l298p"
PACKAGE = "powerso20_slug_down"
BOUNDS = [14.2, 15.9, 3.6]
PAGE = 12
MARKING = dict(policy="verified_literal", text="ST\nL298P", physical_aspect=True,
               rotation_degrees=270, maximum_width_mm=4.4, maximum_height_mm=2.85,
               offset_x_mm=2.45)
INK = ("plastic", [.48, .43, .34], .55)
MATERIALS = {
    "coating": ("plastic", [.023, .021, .024], .52),
    "termination": ("metal", [.67, .64, .61], .28),
}


def solids():
    import cadquery as cq

    # Chamfer on the index corner. The central copper spreads into the end tabs.
    outline = [(-5.5, 6.85), (-4.4, 7.95), (5.5, 7.95), (5.5, -7.95), (-5.5, -7.95)]
    body = cq.Workplane("XY", origin=(0, 0, .24)).polyline(outline).close().extrude(3.36)
    slug = cq.Workplane("XY", origin=(0, 0, .47)).box(6, 9.6, .84)
    for sign in (-1, 1):
        notch = cq.Workplane("XY", origin=(0, sign*7.76, 2)).box(2.86, 2.74, 4)
        body = body.cut(notch)
        tab = cq.Workplane("XY", origin=(0, sign*6.24, .47)).box(2.65, 3.22, .84)
        slug = slug.union(tab)
        recess = cq.Workplane("XY", origin=(0, sign*5, 3.48)).circle(.66).extrude(.3)
        body = body.cut(recess)
    yield "termination", slug.val()
    yield "coating", body.edges("|Z").fillet(.12).edges(">Z").fillet(.075).cut(slug).val()
    profile = [(5.5, 1.36), (6.15, 1.36), (6.46, .26), (7.1, .26),
               (7.1, 0), (6.26, 0), (5.95, 1.1), (5.5, 1.1)]
    for side in (-1, 1):
        for index in range(10):
            y = (4.5-index)*1.27
            strip = cq.Workplane("XZ", origin=(0, y+.235, 0))
            lead = strip.polyline([(side*x, z) for x, z in profile]).close().extrude(.47)
            yield "termination", lead.edges("|Y").fillet(.045).val()
