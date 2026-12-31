"""Cyntec SDER041H-2R2MS display model. Mechanical reference p. 1."""
PART = "electronic_inductor_sder041h_surface_mount_2_2_micro_henry_cyntec_sder041h_2r2ms"
PACKAGE = "sder041h_2r2ms"
BOUNDS = [4.0, 4.0, 1.9]
PAGE = 2
MATERIALS = {"coating": ("plastic", [.029, .028, .031], .48),
             "core": ("plastic", [.017, .016, .018], .47),
             "termination": ("metal", [.66, .63, .61], .29)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))


    yield "core", box(0, 0, .098, 3.86, 4., 1.42).edges("|Z").fillet(.085).val()
    lid = box(0, 0, 1.52, 3.86, 4., .38).edges("|Z").chamfer(.53)
    yield "coating", lid.edges(">Z").fillet(.064).val()
    for s in (-1, 1):
        foot = box(1.545*s, 0, 0, .91, 3.17, .10)
        fold = box(1.959*s, 0, .09, .082, 3.17, .82)
        yield "termination", foot.union(fold).edges("|Y").fillet(.027).val()
