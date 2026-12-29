"""Samtec SSW-108-01-G-T. Sheet 1 table 2 and sheet 3 figure 3."""
PART = "electronic_connector_header_2_54_mm_pitch_through_hole_triple_row_24_pin_socket_samtec_ssw_108_01_g_t"
PACKAGE = "ssw_108_01_g_t"
PAGE = 1
BOUNDS = [20.32, 7.493, 11.15]
MATERIALS = {
    "ceramic": ("plastic", [.016, .015, .018], .45),
    "termination": ("metal", [.80, .49, .16], .32),
    "pin_indicator": ("metal", [.84, .56, .19], .27),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    positions = [((3.5-i)*2.54, (j-1)*2.54) for i in range(8) for j in range(3)]
    block = box(0, 0, .22, 20.32, 7.493, 8.29)
    block = block.faces(">Z").workplane().pushPoints(positions).rect(.90, .90).cutBlind(-6.9)
    # Keep the exterior edges square while beveling each entrance.
    openings = [e for e in block.faces(">Z").edges().vals() if e.Length() < 1]
    yield "ceramic", block.newObject(openings).chamfer(.21).val()
    for x in (-9.92, 0, 9.92):
        yield "ceramic", box(x, 0, 0, .48, 7.45, .22).val()
    for x, y in positions:
        tail = box(x, y, -2.64, .79, .41, 2.86)
        yield "termination", tail.edges("<Z").chamfer(.10).val()
        for s in (-1, 1):
            contact = [(s*u, z) for u, z in [
                (.43, 1.61), (.31, 6.53), (.44, 7.15),
                (.36, 7.15), (.23, 6.54), (.35, 1.61)]]
            yield "pin_indicator", (cq.Workplane("YZ", origin=(x-.29, y, 0))
                                    .polyline(contact).close().extrude(.58).val())
