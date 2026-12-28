"""TE 2041021-4 display model using the TE guide and KiCad fabrication outline."""
PART = "electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_pull_te_connectivity_2041021_4"
PACKAGE = "te_2041021_4"
PAGE = 2
BOUNDS = [28.20, 26.00, 4.30]
MATERIALS = {
    "resin": ("plastic", [.018, .017, .018], .45),
    "shell": ("metal", [.62, .605, .555], .34),
    "termination": ("metal", [.63, .61, .57], .28),
    "spring": ("metal", [.91, .59, .18], .25),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    # Map KiCad board coordinates to the model with +Y towards the signal row.
    outline = [(-13.25, -13.425), (13.35, -13.425), (13.35, 3.715),
               (11.05, 6.015), (11.05, 11.575), (-13.25, 11.575)]
    base = cq.Workplane("XY", origin=(0, 0, .10)).polyline(outline).close().extrude(2.98)
    base = base.cut(box(0, -2.7, .54, 24.35, 22.4, 2.76))
    yield "resin", base.edges("|Z").fillet(.12).val()
    for x, diameter in ((-11.5, .84), (9.5, 1.30)):
        post = cq.Workplane("XY", origin=(x, 9.175, -1)).circle(diameter/2).extrude(1.1)
        yield "resin", post.edges("<Z").chamfer(.13).val()

    cover = cq.Workplane("XY", origin=(0, 0, 3.08)).polyline(outline).close().extrude(.22)
    cut = cq.Workplane("XY", origin=(0, -13.425, 2.95)).circle(5.90).extrude(.6)
    cover = cover.cut(cut)
    for x in (-12.23, 12.23):
        for y in (-8, 1.3):
            slot = box(x, y, 2.95, .51, 4.25, .65).edges("|Z").fillet(.22)
            cover = cover.cut(slot)
    for x in (-8.055, -5.625, -3.125, -.625, 1.875, 4.375, 6.875, 9.375):
        cover = cover.cut(box(x, 9.79, 2.95, .96, 2.24, .6).edges("|Z").fillet(.12))
    yield "shell", cover.edges("|Z").fillet(.055).val()

    for x, y in ((-13.65, 10.175), (11.45, 10.175), (-13.65, -11.325), (13.65, -11.325)):
        yield "shell", box(x, y, 0, .9, 2.22, .18).edges("|Y").fillet(.05).val()
        yield "shell", box(x - (.31 if x > 0 else -.31), y, .18, .18, 2.22, 2.90).val()
    for x in (6.875, 4.375, 1.875, -.625, -3.125, -5.625, -8.055, -9.755, 9.375, -11.055, -12.255):
        yield "termination", box(x, 11.91, 0, .42, 1.33, .15).edges("|X").fillet(.04).val()
        if x > -11:
            finger = box(x, 5.53, .77, .57, 6.20, .15)
            yield "spring", finger.rotate((x, 5.53, .77), (x+1, 5.53, .77), -4).val()
