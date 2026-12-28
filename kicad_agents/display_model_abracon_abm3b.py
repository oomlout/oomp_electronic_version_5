"""Colour the exact uncoloured KiCad ABM3B solid by its physical layer heights."""
from hashlib import sha256
from types import SimpleNamespace

from helper.three_d.kicad_step.step import locate_model

STEP = "Crystal.3dshapes/Crystal_SMD_Abracon_ABM3B-4Pin_5.0x3.2mm.step"
DIGEST = "6ef4449fbb182987b6329eb0eead618ddedfb08a533d431f277596d9d4944e0b"
MATERIALS = {
    "coating": ("metal", [.34, .32, .28], .32),
    "ceramic": ("plastic", [.045, .040, .037], .34),
    "termination": ("metal", [.75, .52, .20], .25),
}


def solids():
    import cadquery as cq
    path = locate_model(STEP)
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Recheck the material boundaries on the changed ABM3B STEP")
    shape = cq.importers.importStep(str(path)).val()
    if len(shape.Faces()) != 64 or not shape.isValid():
        raise ValueError("Expected the reviewed KiCad ABM3B geometry")
    # STEP is a single fused solid. The four pads are 20 µm high and the
    # stainless lid starts at z=0.8. Keep the original bottom chamfer.
    for role, z0, z1 in (("termination", -.1, .02), ("ceramic", .02, .8), ("coating", .8, 1.2)):
        clip = cq.Solid.makeBox(6, 4, z1 - z0, cq.Vector(-3, -2, z0))
        slab = shape.intersect(clip)
        pieces = slab.Solids()
        if len(pieces) != (4 if role == "termination" else 1):
            raise ValueError("Unexpected ABM3B material split")
        for solid in pieces:
            yield role, solid


def select(frequency):
    if frequency not in ("16.000", "12.288", "12.000"):
        raise ValueError("Review the specific order first")
    code = frequency.replace(".", "_")
    value = code.removesuffix("_000")
    esr = 50 if frequency == "16.000" else 70
    part = (f"electronic_crystal_5032_surface_mount_4_pin_{value}_mhz_18_pf_{esr}_ohm_esr"
            f"_abracon_abm3b_{code}mhz_b2_t")
    return SimpleNamespace(__file__=__file__, PART=part, PACKAGE="abm3b", BOUNDS=[5., 3.2, 1.1],
                           PAGE=2, MATERIALS=MATERIALS, solids=solids,
                           MARKING=dict(policy="illustrative_literal", text=frequency,
                                        maximum_width_mm=3.30, maximum_height_mm=.75))
