"""Harwin M20-7830646. M20-783XXXX issue 13 sheet 2, board at Z=0."""
PART = "electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin_socket_harwin_m20_7830646"
PACKAGE = "m20_7830646"
PAGE = 1
BOUNDS = [15.64, 5.04, 11.50]
MATERIALS = {
    "ceramic": ("plastic", [.016, .015, .018], .41),
    "termination": ("metal", [.67, .65, .62], .29),
    "pin_indicator": ("metal", [.61, .60, .57], .35),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    positions = [((i-2.5)*2.54, y) for i in range(6) for y in (-1.27, 1.27)]
    block = box(0, 0, .2, 15.64, 5.04, 8.3)
    block = block.faces(">Z").workplane().pushPoints(positions).rect(.96, .96).cutBlind(-7.5)
    openings = [e for e in block.faces(">Z").edges().vals() if e.Length() < 1]
    yield "ceramic", block.newObject(openings).chamfer(.36).val()
    for x in (-7.62, 7.62):
        yield "ceramic", box(x, 0, 0, .4, 5.04, .2).val()
    for x, y in positions:
        tail = box(x, y, -3., .65, .25, 3.2)
        yield "termination", tail.edges("<Z").chamfer(.09).val()
        for s in (-1, 1):
            # Contact constriction 3.41 mm below the mating face.
            contact = [(s*u, z) for u, z in [
                (.46, 1.), (.35, 5.09), (.46, 5.83),
                (.38, 5.83), (.27, 5.09), (.38, 1.)]]
            yield "pin_indicator", (cq.Workplane("XZ", origin=(x, y+.15, 0))
                                    .polyline(contact).close().extrude(.30).val())
