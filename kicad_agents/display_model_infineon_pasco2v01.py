"""PASCO2V01 Fig. 12 and AN213134 Fig. 1. Top view, pad 1 lower left.

The optical cell is on the left. Only the PCB product legend is reproduced.
Small components and finishes are visual approximations. This is a display
model, not a solder-mask or routing reference.
"""
PART = "electronic_ic_sensor_gas_carbon_dioxide_lg_mlga_14_1_infineon_pasco2v01buma1"
PACKAGE = "lg_mlga_14_1"
BOUNDS = [14., 13.8, 7.48]
PAGE = 34
MATERIALS = {
    "pcb": ("plastic", [.017, .073, .036], .39),
    "coating": ("plastic", [.017, .018, .021], .48),
    "diffuser": ("plastic", [.82, .83, .78], .78),
    "ceramic": ("plastic", [.27, .22, .16], .44),
    "termination": ("metal", [.74, .73, .72], .32),
    "plating": ("metal", [.92, .68, .22], .285),
    "legend": ("plastic", [.84, .86, .77], .58),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    yield "pcb", box(0, 0, .04, 14, 13.8, 1.10).val()
    for y in (-4.95, 4.95):
        for x in (-5.06, -2.53, 0., 2.53, 5.06):
            pad = box(x, y, 0, 2 if abs(x) > 4 else 1.4, 1.5, .04)
            if y < 0 and x < -4:
                pad = pad.edges("|Z and <X and <Y").chamfer(.46)
            yield "plating", pad.val()
    for x, y, w, d in ((-2.65, 2.25, 2.6, 2.85), (-3.8, -2.25, 2.6, 2.85),
                       (3.55, 2.41, 2.8, 2.7), (3.55, -2.41, 2.8, 2.7)):
        yield "plating", box(x, y, 0, w, d, .04).val()
    yield "plating", box(-3, 0, 1.14, 5.92, 10.36, .09).edges("|Z").fillet(.91).val()
    cell = box(-3, 0, 1.23, 5.32, 9.65, 5.97).edges("|Z").fillet(.79).edges(">Z").fillet(.40)
    yield "plating", cell.val()
    yield "diffuser", (cq.Workplane("XY", origin=(-3, -2.25, 7.2)).circle(1.97)
                       .extrude(.28).edges(">Z").fillet(.092).val())
    # Controller, its index and the discrete driver, as seen in the application note.
    yield "coating", box(3.46, -2.47, 1.24, 4, 4, .92).edges(">Z").fillet(.07).val()
    yield "legend", cq.Workplane("XY", origin=(5.03, -.93, 2.16)).circle(.135).extrude(.002).val()
    for angle in range(0, 360, 90):
        for k in range(6):
            pin = box(3.46 + (k-2.5)*.54, -.45, 1.14, .245, .4, .29)
            yield "termination", pin.rotate((3.46, -2.47, 0), (3.46, -2.47, 1), angle).val()
    yield "coating", box(3.19, 2.8, 1.33, 1.36, 3., 1.).edges(">Z").fillet(.05).val()
    for x, y in ((2.24, 1.83), (2.24, 3.77), (4.15, 2.8)):
        yield "termination", box(x, y, 1.14, .79, .39, .36).val()
    for x, y in [(x, .72) for x in (1.83, 2.83, 3.83, 4.83)] + [(5.6, y) for y in (1.9, 2.9, 3.9, 4.9)] + [(x, 5.) for x in (1.85, 2.85, 3.85, 4.85)]:
        yield "ceramic", box(x, y, 1.15, .48, .5, .36).val()
        for delta in (-.34, .34):
            yield "termination", box(x, y+delta, 1.14, .51, .18, .39).val()
    line = cq.Workplane("XY", origin=(2.77, -5.95, 1.14)).text(
        "XENSIV™ PAS CO2", .71, .007, font="Arial", combine=False)
    for letter in line.val().Solids():
        yield "legend", letter
