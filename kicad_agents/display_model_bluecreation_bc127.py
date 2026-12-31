"""BC127 display model. BlueCreation BC127 datasheet. Features and ratings pp. 1–3, module footprint and placement pp. 4–5, audio and pin functions pp. 6–8, order p. 15, product photo p. 16."""
PART = "electronic_module_bluetooth_audio_bluecreation_bc127"
PACKAGE = "bluecreation_bc127"
BOUNDS = [11.8, 18.0, 3.2]
PAGE = 16
MATERIALS = {"coating": ("plastic", [.010, .037, .12], .38),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["gold"] = ("metal", [.80, .57, .19], .31)
MATERIALS["passive"] = ("plastic", [.34, .17, .055], .32)
MATERIALS["ceramic"] = ("plastic", [.80,.76,.66], .43)
MATERIALS["ink"] = ("plastic", [.85,.86,.88], .51)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    pcb = box(0, 0, .04, 11.80, 18., .86, .024)
    perimeter = [(-5.9, 8.1 - i*.8) for i in range(21)]
    perimeter += [(-4.8 + i*.8, -9.) for i in range(13)]
    perimeter += [(5.9, -7.9 + i*.8) for i in range(17)]
    for x, y in perimeter:
        recess = disc(x, y, -.03, .28, .98)
        pcb = pcb.cut(recess)
        ring = recess.cut(disc(x, y, -.05, .17, 1.05))
        edge = box(0, 0, 0, 11.8, 18., .915, .006)
        yield "gold", ring.intersect(edge)
    yield "coating", pcb
    yield "termination", box(0, -1.75, .9, 10.85, 13.68, 2.19, .095)
    yield "termination", box(0, -1.75, 2.94, 10.96, 13.81, .26, .105)
    yield "ceramic", box(1.94, 7.39, .90, 4.96, 2.08, 1.90, .094)
    for x in (-.52, 4.40):
        yield "termination", box(x, 7.39, .90, .52, 2.10, 1.92, .057)
    for x, y in ((-4.18, 5.94), (-3.09, 6.65)):
        yield "passive", box(x, y, .90, 1.07, .46, .44, .035)
        for s in (-1, 1):
            yield "termination", box(x+.46*s, y, .90, .22, .49, .46, .028)
    # Match the substrate legend in the photograph, omitting the variable revision.
    legend = cq.Workplane("XY", origin=(-3.36, 8.41, .896)).text(
        "BC127", .97, .014, font="Arial", combine=False)
    for glyph in legend.solids().vals():
        yield "ink", glyph
