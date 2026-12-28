"""Microchip C04-21380 Rev A REB. Pin one upper left."""
PART = "electronic_ic_interface_usb_to_i2c_spi_uart_vqfn_20_microchip_mcp2222_i_reb"
PACKAGE = "mcp2222_i_reb"
BOUNDS = [3, 3, 0.85]
PAGE = 100
MARKING = dict(policy="illustrative_literal", text="MCP2222", physical_aspect=True,
               rotation_degrees=0, maximum_width_mm=1.72, maximum_height_mm=.34)
INK = ("plastic", [.58, .57, .53], .43)
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.74, .72, .68], .31),
    "pin_indicator": ("plastic", [.42, .41, .38], .50),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    size, _, height = BOUNDS
    side, pitch, width, length = 5, 0.4, 0.2, 0.4
    body = box(0, 0, .035, size, size, height-.035).edges("|Z").fillet(.043).edges(">Z").fillet(.035)
    for i in range(side):
        u = (i - (side-1)/2)*pitch
        for sign in (-1, 1):
            v = sign*(size-length)/2
            for x, y, w, d in ((v, u, length, width), (u, v, width, length)):
                land = box(x, y, 0, w, d, .203).edges("|Z").fillet(.017)
                body = body.cut(land)
                yield "termination", land.val()
    ep = cq.Workplane("XY").polyline([(-.85,.5),(-.5,.85),(.85,.85),(.85,-.85),(-.85,-.85)]).close()
    yield "termination", ep.extrude(.035).val()
    dot = cq.Workplane("XY", origin=(-size*.37, size*.37, height-.01)).circle(size*.034).extrude(.01)
    yield "coating", body.cut(dot).val()
    yield "pin_indicator", dot.val()
