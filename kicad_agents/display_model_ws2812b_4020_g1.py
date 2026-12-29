"""Worldsemi WS2812B-4020-G1 pp. 1–2. Light exits +Y. DIN at +X."""
PART = "electronic_led_4020_side_view_rgb_ws2812b_worldsemi_ws2812b_4020_g1"
PACKAGE = "ws2812b_4020_g1"
PAGE = 1
BOUNDS = [3.98, 1.70, 2.]
MATERIALS = {
    "ceramic": ("plastic", [.84, .83, .76], .34),
    "coating": ("lens", [.76, .69, .49], .24),
    "termination": ("metal", [.71, .70, .67], .26),
}


def solids():
    import cadquery as cq

    def profile(y, half_x, half_z, cut):
        x, z = half_x, half_z
        return cq.Workplane("XZ", origin=(0, y, 1)).polyline([
            (-x + cut, z), (x - cut, z), (x, z - cut), (x, -z + cut),
            (x - cut, -z), (-x + cut, -z), (-x, -z + cut), (-x, z - cut)
        ]).close()

    # The viewing window narrows down to the encapsulated die area.
    bezel = cq.Workplane("XZ", origin=(0, .85, 1)).polyline([
        (-1.64, 1), (1.99, 1), (1.99, -.97), (-1.99, -.97), (-1.99, .65)
    ]).close().extrude(.65).edges("|Y").fillet(.055)
    window = cq.Solid.makeLoft([profile(.851, 1.51, .685, .24).val(),
                                profile(.19, 1.28, .44, .12).val()], True)
    yield "ceramic", bezel.cut(window).val()
    yield "coating", profile(.32, 1.32, .48, .14).extrude(.12).val()
    rear = cq.Workplane("XZ", origin=(0, .20, 1)).rect(3.89, 1.91).extrude(.96)
    rear = rear.edges("|Y").fillet(.10).edges("<Y").fillet(.07)
    dimple = cq.Workplane("XZ", origin=(0, -.62, 1.1)).circle(.37).extrude(.18)
    rear = rear.cut(dimple)
    for x in (-1.275, -.425, .425, 1.275):
        strip = cq.Workplane("YZ", origin=(x - .205, 0, 0)).polyline([
            (-.85, .85), (-.85, 0), (.04, 0), (.04, .15), (-.70, .15), (-.70, .85)
        ]).close().extrude(.41)
        strip = strip.edges("|X and <Y and <Z").fillet(.11)
        rear = rear.cut(strip)
        yield "termination", strip.val()
    yield "ceramic", rear.val()
