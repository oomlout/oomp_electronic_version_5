"""Micro Crystal RV-3028-C7. Application manual sections 8.1 and 8.2."""
PART = "electronic_ic_clock_management_real_time_clock_son_8_micro_crystal_rv_3028_c7_32_768khz_1ppm_ta_qc"
PACKAGE = "micro_crystal_c7"
BOUNDS = [1.5, 3.2, .8]
PAGE = 108
MARKING = dict(policy="verified_literal", text="3028", maximum_width_mm=1.06,
               maximum_height_mm=.37, rotation_degrees=270, offset_x_mm=-.31,
               offset_y_mm=-.66, physical_aspect=True)
INK = ("plastic", [.054, .049, .042], .54)
MATERIALS = {"ceramic": ("plastic", [.026, .026, .035], .45),
             "coating": ("metal", [.79, .574, .254], .32),
             "termination": ("metal", [.87, .579, .202], .27),
             "pin_indicator": INK}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    corners = [(s*.75, t*1.6) for s in (-1, 1) for t in (-1, 1)]
    slots = cq.Workplane("XY").pushPoints(corners).circle(.085).extrude(.81)
    yield "ceramic", box(0, 0, .018, 1.5, 3.2, .632).cut(slots).val()
    for x in (-.45, .45):
        for y in (-1.35, -.45, .45, 1.35):
            pad = box(x, y, 0, .5, .4, .018)
            if (x, y) == (-.45, 1.35):
                pad = pad.edges("|Z and <X and >Y").chamfer(.081)
            yield "termination", pad.val()
    lid = box(0, 0, .65, 1.41, 3.11, .148).edges("|Z").fillet(.084)
    yield "coating", lid.edges(">Z").fillet(.017).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-.31, .995, .798)).circle(.125).extrude(.002).val()
