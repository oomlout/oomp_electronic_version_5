"""Molex SD-48037-002 E. PCB plane Z 2.0. Plug points towards negative Y."""
PART = "electronic_connector_usb_a_surface_mount_4_pin_right_angle_gold_molex_480371000"
PACKAGE = "molex_480371000"
PAGE = 1
BOUNDS = [12.70, 21.28, 5.07]
MATERIALS = {"shell": ("metal", [.59, .56, .50], .33),
             "housing": ("plastic", [.014, .014, .017], .39),
             "termination": ("metal", [.67, .65, .62], .35),
             "mating": ("metal", [.86, .54, .16], .24)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h)

    shell = box(0, -10.4, 2.82, 12., 14.8, 4.5).edges("|Y").fillet(.37)
    bore = box(0, -10.4, 2.82, 11.46, 15., 3.96).edges("|Y").fillet(.2)
    shell = shell.cut(bore).cut(box(0, -10.4, 5., .045, 15., .5))
    for s in (-1, 1):
        shell = shell.cut(box(s*3.0, -11.6, 2.82, 2.9, 2.4, 5.))
        shell = shell.union(box(s*5.86, -1., 3.88, .28, 4.04, 2.38))
        shell = shell.union(box(s*6.06, -1.96, 2.43, .58, 2.04, .42))
        shell = shell.union(box(s*5.81, 0, 1.48, .34, 2., 2.96).edges("|X and <Z").fillet(.89))
        yield "housing", cq.Workplane("XY", origin=(2.25*s, 0, .8)).circle(.5).extrude(1.38).val()
    yield "shell", shell.val()
    yield "housing", box(0, -1., 3.525, 11.38, 4., 2.75).val()
    yield "housing", box(0, -10.13, 3.85, 11.32, 14.26, 1.86).edges("<Y").chamfer(.12).val()
    for x in (-3.5, -1., 1., 3.5):
        start = -16.98 if abs(x) > 2 else -16.01
        yield "mating", box(x, (start-3.)/2, 2.84, 1.1, -3.-start, .16).val()
        tail = (cq.Workplane("YZ", origin=(x-.30, 0, 0)).polyline([
            (.72, 2.43), (1.17, 2.43), (2.20, 2.), (3.48, 2.),
            (3.48, 2.19), (2.24, 2.19), (1.21, 2.62), (.72, 2.62)])
            .close().extrude(.60))
        yield "termination", tail.val()
