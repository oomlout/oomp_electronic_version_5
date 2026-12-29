"""ASE series p. 5 and LCSC C5144844. Top view, EN at bottom left."""
PART = "electronic_oscillator_3225_surface_mount_4_pin_24_mhz_3_3_volt_cmos_abracon_ase_24_000mhz_l_c_t"
PACKAGE = "ase_3225"
PAGE = 5
BOUNDS = [3.2, 2.5, 1.2]
MARKING = dict(policy="verified_literal", text="24.0", physical_aspect=True,
               maximum_width_mm=1.26, maximum_height_mm=.44, offset_y_mm=.30)
INK = ("plastic", [.065, .055, .05], .39)
MATERIALS = {"ceramic": ("plastic", [.041, .034, .04], .37),
             "coating": ("metal", [.58, .56, .54], .39),
             "termination": ("metal", [.90, .53, .18], .28),
             "pin_indicator": INK}


def solids():
    import cadquery as cq

    def slab(z, w, d, h, r):
        return (cq.Workplane("XY", origin=(0, 0, z)).box(w, d, h, centered=(True, True, False))
                .edges("|Z").fillet(r))

    base = slab(.035, 3.2, 2.5, .945, .095)
    for s in (-1, 1):
        for side in (-1, 1):
            cut = cq.Workplane("XY").center(1.6*s, .42*side).circle(.115).extrude(1.02)
            base = base.cut(cut)
            edge = [(.60, .50), (1.50, .50), (1.50, 1.15), (.60, 1.15)]
            if s == side == -1:
                edge = [(.60, .72), (.82, .50), *edge[1:]]
            pad = cq.Workplane("XY").polyline([(s*x, side*y) for x, y in edge]).close()
            yield "termination", pad.extrude(.035).val()
    yield "ceramic", base.val()
    yield "termination", slab(.98, 3.16, 2.44, .085, .18).val()
    yield "coating", slab(1.065, 2.96, 2.21, .134, .19).edges(">Z").fillet(.047).val()
    yield "pin_indicator", cq.Solid.makeCylinder(.075, .001, (-.86, -.51, 1.199))
