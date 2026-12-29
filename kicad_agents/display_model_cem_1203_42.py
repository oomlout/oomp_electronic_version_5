"""CUI CEM-1203(42), appearance drawing rotated to the kit polarity."""
PART = "electronic_buzzer_magnetic_passive_through_hole_12_mm_2048_hz_cui_cem_1203_42"
PACKAGE = "cem_1203_42"
PAGE = 2
BOUNDS = [12., 12., 14.]
MATERIALS = {"coating": ("plastic", [.014, .014, .017], .41),
             "termination": ("metal", [.77, .57, .21], .3),
             "legend": ("plastic", [.70, .68, .62], .4)}


def solids():
    import cadquery as cq

    case = (cq.Workplane("XY").circle(6).extrude(8.494)
            .edges().fillet(.09).faces(">Z").workplane().hole(2.3, 4.0))
    relief = cq.Workplane("XY").circle(5.05).extrude(.75)
    seam = cq.Workplane("XY", origin=(0, 0, 2.48)).circle(6.1).circle(5.74).extrude(.52)
    # Preserve both diameter extrema when tessellating circular edges.
    case = case.cut(relief).cut(seam)
    quarter = cq.Workplane("XY", origin=(4, 4, 4)).box(8, 8, 12)
    shell = case.intersect(quarter).val()
    for angle in (0, 90, 180, 270):
        yield "coating", shell.rotate((0, 0, 0), (0, 0, 1), angle)
    for x in (-3.25, 3.25):
        lead = cq.Workplane("XY", origin=(x, 0, -5.5)).circle(.3).extrude(6.25)
        yield "termination", lead.val()

    # Print directly on the port face. No second decal on the flat top.
    for label, radius, start, step in (("CEM-1203(42)", 4., 178., -16.), ("CUI", -4., 42., 15.)):
        face = cq.Workplane("XY", origin=(0, radius, 8.494))
        for i, ch in enumerate(label):
            glyph = face.text(ch, 1.61, .006, font="Arial", combine=False)
            for solid in glyph.val().Solids():
                yield "legend", solid.rotate((0, 0, 0), (0, 0, 1), start + step*i)
    plus = cq.Workplane("XY", origin=(3.55, 0, 8.494))
    yield "legend", plus.rect(.18, 1.55).extrude(.006).union(plus.rect(1.55, .18).extrude(.006)).val()
