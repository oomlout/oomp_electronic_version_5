"""MAX30105, drawing 21-1048 D. Optical detail approximated from SEN-14045."""
PART = "electronic_ic_sensor_optical_particle_olga_14_maxim_integrated_max30105efd_plus_t"
PACKAGE = "max30105_oesip14"
BOUNDS = [3.3, 5.6, 1.55]
PAGE = 33
MATERIALS = {
    "substrate": ("plastic", [.085, .065, .056], .46),
    "coating": ("plastic", [.019, .015, .018], .28),
    "frame": ("plastic", [.085, .096, .119], .39),
    "glass": ("lens", [.11, .12, .15], .11),
    "termination": ("metal", [.72, .39, .085], .31),
    "bond": ("metal", [.87, .57, .21], .26),
    "silicon": ("metal", [.21, .128, .055], .27),
    "junction": ("plastic", [.019, .017, .024], .15),
    "grid": ("metal", [.39, .34, .28], .31),
    "emitter": ("plastic", [.77, .68, .49], .24),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for x in (-1.2, 1.2):
        for i in range(7):
            yield "termination", box(x, 2.4 - .8*i, 0, .70, .30, .018).val()
    substrate = box(0, 0, .018, 3.3, 5.6, .282)
    dot = cq.Workplane("XY", origin=(-.45, 2.2, .018)).circle(.125).extrude(.008)
    yield "substrate", substrate.cut(dot).val()
    yield "termination", dot.val()
    shell = box(0, 0, .30, 3.3, 5.6, 1.05).edges("|Z").fillet(.035)
    rim = box(0, 0, 1.35, 3.10, 5.40, .20).edges(">Z").fillet(.018)
    frame = box(0, 0, 1.35, 2.58, 4.87, .20).edges("|Z").chamfer(.39)
    yield "coating", rim.cut(frame).val()
    for y, d in ((.822, 2.75), (-1.64, 1.094)):
        hole = box(0, y, 1.06, 1.97, d, .60).edges("|Z").fillet(.27)
        shell, frame = shell.cut(hole), frame.cut(hole)
        yield "glass", box(0, y, 1.46, 1.97, d, .09).edges("|Z").fillet(.27).val()
    yield "coating", shell.val()
    yield "frame", frame.val()

    # Approximate visible dies and bond fingers. No inferred production code.
    yield "silicon", box(0, .87, 1.06, 1.48, 2.34, .14).val()
    for i in range(5):
        for j in range(2):
            yield "junction", box((i-2)*.27, 1.28+j*.48, 1.20, .25, .46, .013).val()
    for i in range(4):
        for j in range(5):
            yield "grid", box((i-1.5)*.085, .31+(j-2)*.105, 1.20, .062, .08, .014).val()
    for x in (-.83, .83):
        for i in range(12):
            yield "bond", box(x, -.23+i*.184, 1.06, .105, .055, .16).val()
    for x, role in zip((-.62, 0, .62), ("emitter", "junction", "silicon")):
        yield "bond", box(x, -1.64, 1.06, .42, .49, .105).val()
        yield role, box(x, -1.64, 1.165, .335, .35, .105).edges("|Z").fillet(.025).val()
        yield "bond", box(x, -1.64, 1.27, .055, .055, .012).val()
