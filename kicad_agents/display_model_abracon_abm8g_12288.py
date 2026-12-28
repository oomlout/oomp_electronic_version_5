"""Abracon ABM8G 08.13.15, page 2. Glass seal and ceramic lid."""
PART = "electronic_crystal_3225_surface_mount_4_pin_12_288_mhz_10_pf_80_ohm_esr_abracon_abm8g_12_288mhz_4y_t3"
PACKAGE = "abracon_abm8g_3225"
BOUNDS = [3.2, 2.5, 1.]
PAGE = 2
MARKING = dict(policy="verified_literal", text="12.2", physical_aspect=True,
               maximum_width_mm=1.31, maximum_height_mm=.38)
INK = ("plastic", [.53, .50, .44], .41)
MATERIALS = {
    "coating": ("plastic", [.059, .052, .052], .37),
    "ceramic": ("plastic", [.033, .038, .049], .38),
    "seal": ("plastic", [.105, .095, .09], .18),
    "termination": ("metal", [.91, .54, .15], .26),
}


def solids():
    import cadquery as cq

    def slab(z, x, y, h, r):
        return cq.Workplane("XY", origin=(0, 0, z)).box(x, y, h, centered=(True, True, False)).edges("|Z").fillet(r)

    yield "ceramic", slab(.03, 3.2, 2.5, .48, .07).val()
    yield "seal", slab(.51, 3.13, 2.43, .11, .11).val()
    yield "coating", slab(.62, 3.03, 2.33, .38, .134).edges(">Z").fillet(.045).val()
    for sign in (-1, 1):
        for side in (-1, 1):
            pad = [(sign*x, side*y) for x, y in
                   [(.4, .35), (1.55, .35), (1.59, .4), (1.59, 1.16),
                    (1.52, 1.245), (.45, 1.245), (.4, 1.19)]]
            yield "termination", cq.Workplane("XY").polyline(pad).close().extrude(.03).val()
