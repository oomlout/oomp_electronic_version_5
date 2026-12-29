"""Septentrio 410501, landscape top view, v1.1.1 pp. 9 and 12."""
PART = "electronic_module_gnss_rtk_septentrio_410501"
PACKAGE = "septentrio_410501"
PAGE = 9
BOUNDS = [22.8, 16.4, 2.4]
MARKING = dict(policy="verified_literal", text="mosaic-G5\nP3", physical_aspect=True,
               maximum_width_mm=8.8, maximum_height_mm=3.45, offset_x_mm=3.02, offset_y_mm=3.77)
INK = ("plastic", [.018, .017, .017], .5)
MATERIALS = {
    "pcb": ("plastic", [.018, .119, .067], .41),
    "termination": ("metal", [.93, .63, .24], .32),
    "can": ("metal", [.63, .62, .60], .29),
    "coating": ("plastic", [.91, .90, .87], .54),
}


def lands():
    # 54 perimeter terminals and 40 grounds. Hole marks the rightmost pad on top.
    for sign in (-1, 1):
        for i in range(-7, 8):
            yield 1.2*i, 7.15*sign, .8, 1.5
        for i in range(12):
            yield 10.35*sign, 1.2*(i-5.5), 1.5, .8
        for j, count in ((.75, 10), (2.25, 8), (3.75, 8)):
            for i in range(count):
                x = (i-(count-1)/2)*1.5
                if j > 1 or abs(x) >= 5.25:
                    yield x, sign*j, 1.1, 1.1


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "pcb", box(0, 0, .032, 22.8, 16.4, .768).edges("|Z").fillet(.12).val()
    for x, y, w, d in lands():
        yield "termination", box(x, y, 0, w, d, .032).edges("|Z").fillet(.065).val()
    can = box(0, 0, .8, 22.27, 15.85, 1.55).edges("|Z").fillet(.52).edges(">Z").fillet(.24)
    hole = cq.Workplane("XY", origin=(9.22, 6.18, .74)).circle(.52).extrude(1.75)
    yield "can", can.cut(hole).val()
    label = box(0, 0, 2.35, 21.04, 14.68, .05).edges("|Z").fillet(.36)
    yield "coating", label.cut(hole).val()
