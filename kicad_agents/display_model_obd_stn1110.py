"""OBD Solutions STN1110DSG pp. 5, 29. Display model, pin 1 upper left."""
PART = "electronic_ic_interface_obd_to_uart_interpreter_qfn_28_obd_solutions_stn1110_i_mm"
PACKAGE = "stn1110_qfn_s_28"
BOUNDS = [6., 6., .90]
PAGE = 29
MATERIALS = {
    "coating": ("plastic", [.034, .032, .029], .57),
    "termination": ("metal", [.70, .68, .65], .30),
}


def solids():
    import cadquery as cq
    shell = cq.Workplane("XY").box(6, 6, .88).translate((0, 0, .46))
    dot = cq.Workplane("XY", origin=(-2.26, 2.26, .84)).circle(.205).extrude(.12)
    shell = shell.edges("|Z").fillet(.03).faces(">Z").edges().chamfer(.027).cut(dot)
    ep = cq.Workplane("XY").box(3.7, 3.7, .02).translate((0, 0, .01))
    yield "termination", ep.val()
    for i in range(7):
        pin = cq.Workplane("XY").box(.4, .38, .2).translate((-2.8, 1.95 - i * .65, .1))
        pin = pin.edges("|Z and >X").fillet(.184)
        for a in (0, 90, 180, 270):
            rotated = pin.rotate((0, 0, 0), (0, 0, 1), a)
            shell = shell.cut(rotated)
            yield "termination", rotated.val()
    yield "coating", shell.val()
