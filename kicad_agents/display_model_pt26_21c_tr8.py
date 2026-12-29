"""Everlight PT26-21C/TR8, viewed from the solder side of the PCB."""
PART = "electronic_sensor_ambient_light_phototransistor_reverse_mount_everlight_pt26_21c_tr8"
PACKAGE = "pt26_21c_tr8"
BOUNDS = [3.2, 1.6, 1.9]
PAGE = 2
MATERIALS = {
    "coating": ("plastic", [.87, .82, .66], .30),
    "termination": ("metal", [.74, .73, .69], .28),
    "lens": ("lens", [.68, .64, .54], .16),
    "collector": ("plastic", [.008, .29, .15], .34),
}


def solids():
    import cadquery as cq

    def box(x, z, w, d, h):
        return cq.Workplane("XY", origin=(x, 0, z)).box(w, d, h, centered=(True, True, False))

    # Dome faces down through the PCB. Its apex is the origin in Z.
    dome = cq.Workplane("XY", origin=(0, 0, .8)).sphere(.8)
    stem = cq.Workplane("XY", origin=(0, 0, .8)).circle(.8).extrude(.75)
    yield "lens", stem.union(dome).val()
    board = box(0, 1.55, 3.1, 1.6, .30)
    yield "coating", board.val()
    for side in (-1, 1):
        wrap = box(1.3 * side, 1.5, .6, 1.6, .40)
        yield "termination", wrap.cut(board).val()
    # Back face, collector tab points to terminal 2.
    symbol = box(-.22, 1.85, 1., .92, .008).union(box(.58, 1.85, .60, .38, .008))
    yield "collector", symbol.val()
