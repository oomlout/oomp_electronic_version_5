"""Abracon ASV, KiCad ASV-4Pin STEP with the ceramic section shortened by 40 µm."""
from hashlib import sha256

from helper.three_d.kicad_step.step import locate_model

PART = "electronic_oscillator_7050_surface_mount_4_pin_16_mhz_3_3_volt_hcmos_abracon_asv_16_000mhz_ej_t"
PACKAGE = "abracon_asv_16"
PAGE = 4
BOUNDS = [7., 5.08, 1.8]
STEP = "Oscillator.3dshapes/Oscillator_SMD_Abracon_ASV-4Pin_7.0x5.1mm.step"
DIGEST = "719d103957ab4de573f5e7c45943a4fcf4a7dcb8cd55dc9ee0be623f7a2a5884"
MATERIALS = {"coating": ("metal", [.43, .41, .37], .35),
             "ceramic": ("plastic", [.027, .024, .023], .37),
             "termination": ("metal", [.83, .52, .16], .27)}


def solids():
    import cadquery as cq
    path = locate_model(STEP)
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Review the changed ASV STEP before separating metal from ceramic")
    shape = cq.importers.importStep(str(path)).val()
    if len(shape.Faces()) != 176 or not shape.isValid():
        raise ValueError("Check ASV shape and face boundaries")

    def slab(low, high):
        return shape.intersect(cq.Solid.makeBox(8, 6, high-low, cq.Vector(-4, -3, low)))

    # The bottom face contains four separate pad outlines and the ceramic.
    base = slab(-.1, 1.)
    pads = [f for f in shape.Faces() if f.BoundingBox().zmax < .001 and 1 < f.Area() < 1.3]
    if len(pads) != 4:
        raise ValueError("Expected four ASV terminal profiles")
    for face in pads:
        post = cq.Solid.extrudeLinear(face.outerWire(), [], cq.Vector(0, 0, .4))
        lead = base.intersect(post)
        base = base.cut(post)
        yield "termination", lead
    yield "ceramic", base
    yield "termination", slab(1.04, 1.14).translate((0, 0, -.04))
    yield "coating", slab(1.14, 2.).translate((0, 0, -.04))
