"""Same Sky CVS-1508 in service. No removable masking sticker or date stamp."""
import math

PART = "electronic_speaker_through_hole_15_mm_8_ohm_same_sky_cvs_1508"
PACKAGE = "speaker_cvs_1508"
BOUNDS = [15., 15., 13.3]
PAGE = 1
MATERIALS = {
    "coating": ("plastic", [.019, .018, .020], .43),
    "grille": ("plastic", [.023, .023, .026], .36),
    "cone": ("plastic", [.007, .006, .007], .31),
    "termination": ("metal", [.64, .61, .55], .32),
}


def solids():
    import cadquery as cq

    def cylinder(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    # The leads extend below the seating plane. Positive at footprint Y -3.8.
    for y in (-3.8, 3.8):
        yield "termination", cylinder(0, y, 0, .4, 5.8).edges("<Z").chamfer(.06).val()
    # Opposite seam axes keep both diameter extrema in the tessellated mesh.
    base = cylinder(0, 0, 5.8, 7.5, .54).edges("<Z").fillet(.16)
    yield "coating", base.rotate((0, 0, 0), (0, 0, 1), 90).val()
    body = cylinder(0, 0, 6.34, 7.5, 6.64).edges(">Z").fillet(.16)
    body = body.cut(cylinder(0, 0, 12.15, 5.5, 1.2))
    yield "coating", body.val()
    yield "cone", cylinder(0, 0, 12.15, 5.42, .18).val()
    grille = cylinder(0, 0, 12.98, 7.48, .32)
    holes = [(0., 0.)] + [(3.05*math.cos(i*math.pi/4), 3.05*math.sin(i*math.pi/4))
                          for i in range(8)]
    grille = grille.faces(">Z").workplane().pushPoints(holes).hole(1.26)
    yield "grille", grille.edges(">Z").fillet(.04).val()
