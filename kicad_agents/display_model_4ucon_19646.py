"""4UCON file 147, 19646 A5. Entry at Y=0, board at Z=0."""
PART = "electronic_connector_memory_card_sd_surface_mount_9_pin_right_angle_push_push_4ucon_19646"
PACKAGE = "4ucon_19646"
BOUNDS = [30.1, 30.24, 3.5]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.014, .015, .017], .42),
             "termination": ("metal", [.67, .66, .63], .29),
             "shell": ("metal", [.54, .55, .57], .31),
             "gold": ("metal", [.87, .60, .21], .29)}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    notch = cq.Workplane("XY", origin=(0, 0, -1)).circle(9.8).extrude(5)
    base = block(0, 14.4, .26, 28.1, 28.8, .32).edges("|Z").fillet(.25)
    yield "coating", base.cut(notch).val()
    for x in (-12.22, 11.98):
        peg = cq.Workplane("XY", origin=(x, 5.5, -.7)).circle(.7).extrude(.8)
        yield "coating", peg.edges("<Z").chamfer(.09).val()
    yield "coating", block(0, 27.5, 1.52, 28, 2.6, 2.2).val()
    lid = block(0, 14.4, 2.71, 28.5, 28.8, .18).edges("|Z").fillet(.23).cut(notch)
    lid = lid.cut(block(13.85, 8.8, 2.7, 1.7, 5.5, 1))
    yield "shell", lid.val()
    for sign, y in [(-1, 7.6), (1, 8.8)]:
        yield "coating", block(sign*13.15, 13.1, 1.52, 1.84, 26.2, 2.2).val()
        wall = block(sign*14.16, 14.4, 1.36, .18, 28.8, 2.52)
        for offset in (3.2, 12.7, 24.8):
            wall = wall.cut(block(sign*14.16, offset, 1.42, 1, 2.5, .68))
        yield "shell", wall.val()
        tab = block(sign*14.61, y, .10, .88, 1.5, .20)
        yield "gold", tab.edges("|Z").fillet(.065).val()
    for x in (-13.20, -9.85, -8.15, -5.73, -3.23, -.73, 1.02, 2.52, 4.27, 6.77, 9.27):
        profile = [(28.8, .08), (29, 0), (30.24, 0), (30.24, .18),
                   (29.12, .18), (28.8, .52)]
        tail = cq.Workplane("YZ", origin=(x-.275, 0, 0)).polyline(profile).close()
        yield "termination", tail.extrude(.55).val()
        if x not in (-13.20, 1.02):
            leaf = [(19, .44), (20.4, .96), (21, .96), (26.2, .5),
                    (26.2, .66), (21, 1.12), (20.4, 1.12), (19, .60)]
            yield "gold", cq.Workplane("YZ", origin=(x-.31, 0, 0)).polyline(leaf).close().extrude(.62).val()
