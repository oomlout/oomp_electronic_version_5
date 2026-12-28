"""DF40HC(3.0)-70DS-0.4V(51) Nominal display model in millimetres."""
PART = "electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_socket_3_mm_stack_hirose_df40hc_3_0_70ds_0_4v_51"
PACKAGE = "df40hc_3_0_70ds_0_4v_51"
BOUNDS = [16.6, 3.38, 2.9]
PAGE = 6
MATERIALS = {
    "substrate": ("plastic", [.018, .021, .028], .43),
    "termination": ("metal", [.74, .66, .51], .32),
    "coating": ("metal", [.85, .57, .19], .27),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    tray = box(0, 0, .08, 16.6, 2.94, 2.82).edges("|Z").fillet(.095)
    recess = box(0, 0, 1.68, 15.74, 2.12, 1.49).edges("|Z").fillet(.14)
    yield "substrate", tray.cut(recess).val()
    yield "substrate", box(0, 0, 1.68, 14.85, .82, 1.13).edges("|Z").fillet(.16).val()
    for i in range(35):
        x = (i - 17)*.4
        for s in (-1, 1):
            yield "termination", box(x, s*1.395, 0, .12, .59, .08).val()
            profile = [(1.06,1.71), (1.06,2.74), (.97,2.74), (.81,2.39), (.9,2.02), (.95,1.71)]
            spring = cq.Workplane("YZ", origin=(x-.06,0,0)).polyline([(s*y,z) for y,z in profile])
            yield "coating", spring.close().extrude(.12).val()
