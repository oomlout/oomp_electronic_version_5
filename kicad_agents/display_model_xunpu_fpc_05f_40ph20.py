"""XUNPU FPC-05F-40PH20, FPC-05F-NPH20 drawing, closed. Cable enters from -Y."""
PART = "electronic_connector_fpc_0_5_mm_pitch_surface_mount_40_pin_right_angle_bottom_contact_flip_lock_xunpu_fpc_05f_40ph20"
PACKAGE = "xunpu_fpc_05f_40ph20"
BOUNDS = [24.4, 5.12, 2.]
PAGE = 1
MATERIALS = {
    "ceramic": ("plastic", [.85, .80, .71], .30),
    "coating": ("plastic", [.020, .021, .026], .23),
    "termination": ("metal", [.70, .71, .71], .23),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY").box(w, d, h).translate((x, y, z))

    # Ivory housing, with a cable bed and narrow pin comb under the dark latch.
    rear = box(0, .72, 1.055, 24.4, 2.12, 1.89).edges("|Z").fillet(.055)
    bed = box(0, -1.38, .26, 22.6, 2.36, .26)
    yield "ceramic", rear.union(bed).edges(">Z").fillet(.04).val()
    for side in (-1, 1):
        wall = box(side * 11.69, -1.45, 1.035, 1.02, 2.22, 1.81)
        yield "ceramic", wall.edges("|X").fillet(.065).val()
        yield "termination", box(side * 11.44, -.82, .065, 1.43, 2.28, .13).edges("|Z").fillet(.06).val()
    lid = box(0, -1.44, 1.315, 22.27, 2.15, 1.064).edges("|X").fillet(.10)
    lid = lid.cut(box(0, -.75, 1.80, 20.57, .77, .68))
    yield "coating", lid.val()
    for i in range(40):
        x = 9.75 - i * .50
        yield "termination", box(x, 2.00, .08, .22, 1.12, .16).edges("|X").fillet(.04).val()
        yield "termination", box(x, -1.225, .435, .21, 1.84, .10).edges("|X").fillet(.035).val()
        yield "termination", box(x, -.736, 1.66, .22, .69, .19).edges("|X").fillet(.04).val()
