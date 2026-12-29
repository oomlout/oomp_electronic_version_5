"""Hong Cheng HC-PM254-8.5H-2x16PZ. Sheet 1, top view."""
PART = "electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_32_pin_female_hong_cheng_hc_pm254_8_5h_2x16pz"
PACKAGE = "hc_pm254_2x16"
PAGE = 1
BOUNDS = [41.04, 5.0, 11.5]
MATERIALS = {
    "ceramic": ("plastic", [.016, .015, .018], .45),
    "termination": ("metal", [.80, .49, .16], .32),
    "pin_indicator": ("metal", [.84, .56, .19], .27),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    positions = [((7.5-i)*2.54, (j-.5)*2.54) for i in range(16) for j in range(2)]
    block = box(0, 0, .22, 41.04, 5.0, 8.28)
    block = block.faces(">Z").workplane().pushPoints(positions).rect(.90, .90).cutBlind(-6.9)
    # Keep the exterior edges square while beveling each entrance.
    openings = [e for e in block.faces(">Z").edges().vals() if e.Length() < 1]
    yield "ceramic", block.newObject(openings).chamfer(.21).val()
    for x in (-20.26, 0, 20.26):
        yield "ceramic", box(x, 0, 0, .48, 4.98, .22).val()
    for x, y in positions:
        tail = box(x, y, -3., .64, .40, 3.22)
        yield "termination", tail.edges("<Z").chamfer(.10).val()
        for s in (-1, 1):
            contact = [(s*u, z) for u, z in [
                (.43, 1.61), (.31, 6.53), (.44, 7.15),
                (.36, 7.15), (.23, 6.54), (.35, 1.61)]]
            yield "pin_indicator", (cq.Workplane("YZ", origin=(x-.29, y, 0))
                                    .polyline(contact).close().extrude(.58).val())
