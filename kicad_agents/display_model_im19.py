"""FMI IM19 guide section 2.4. Upper-left pin one, positive X up."""
PART = "electronic_module_sensor_imu_fmi_im19"
PACKAGE = "im19"
BOUNDS = [14.8, 18.4, 3.2]
PAGE = 5
MARKING = dict(policy="verified_literal", text="FMI\nIM19", physical_aspect=True,
               maximum_width_mm=4.62, maximum_height_mm=4.95, rotation_degrees=270,
               offset_x_mm=-3.04, offset_y_mm=4.4)
INK = ("plastic", [.034, .032, .033], .49)
MATERIALS = {
    "pcb": ("plastic", [.01, .124, .044], .39),
    "shield": ("metal", [.65, .64, .62], .33),
    "coating": ("plastic", [.88, .86, .81], .6),
    "termination": ("metal", [.78, .59, .25], .32),
    "pin_indicator": INK,
}


def solids():
    import cadquery as cq

    def block(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "termination", block(.52, 1.52, 0, 3, 3, .035).val()
    pcb = block(0, 0, .035, 14.8, 18.4, .765)
    for side in (-1, 1):
        for index in range(10):
            y = (4.5 - index) * 1.27
            drill = cq.Workplane("XY", origin=(side*7.4, y, 0)).circle(.24).extrude(.81)
            pad = block(side*7, y, 0, .8, .8, .8)
            pcb = pcb.cut(pad)
            yield "termination", pad.cut(drill).val()
    yield "pcb", pcb.val()
    cover = block(0, 0, .8, 13.39, 18.1, 2.34)
    yield "shield", cover.edges("|Z").fillet(.28).edges(">Z").fillet(.14).val()
    label = block(0, 0, 3.14, 12.58, 16.17, .058)
    yield "coating", label.edges("|Z").fillet(.86).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-5., 6.98, 3.198)).circle(.4).extrude(.002).val()
