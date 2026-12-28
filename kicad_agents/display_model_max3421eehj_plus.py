"""MAX3421E H32+1 display envelope. Approximate gull-wing bends."""
PART = "electronic_ic_interface_usb_host_peripheral_tqfp_32_maxim_max3421eehj_plus"
PACKAGE = "max3421eehj_plus"
BOUNDS = [7, 7, 1.1]
PAGE = 1
MARKING = dict(policy="illustrative_literal", text="3421E", maximum_width_mm=2.85,
               maximum_height_mm=.66, rotation_degrees=270, offset_x_mm=.40, physical_aspect=True)
INK = ("plastic", [.32, .32, .30], .48)
MATERIALS = {
    "coating": ("plastic", [.018, .018, .021], .46),
    "termination": ("metal", [.71, .70, .68], .33),
}


def solids():
    import cadquery as cq
    body = cq.Workplane("XY", origin=(0, 0, .60)).box(5, 5, 1).edges().chamfer(.1)
    dimple = cq.Workplane("XY", origin=(-1.82, 1.82, 1.40)).sphere(.40)
    yield "coating", body.cut(dimple).val()
    profile = [(2.5, .51), (2.70, .51), (2.87, .07), (2.95, 0), (3.50, 0),
               (3.50, .12), (2.99, .12), (2.81, .57), (2.74, .63), (2.5, .63)]
    for angle in range(0, 360, 90):
        for i in range(8):
            y = (i-3.5)*.50
            leg = cq.Workplane("XZ", origin=(0, y+.11, 0)).polyline(profile).close().extrude(.22)
            yield "termination", leg.edges("|Y").fillet(.022).rotate((0, 0, 0), (0, 0, 1), angle).val()
