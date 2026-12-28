"""ST LPS28DFW, DS13317 figure 19. Nominal sealing neck and through port."""
PART = "electronic_ic_sensor_pressure_cclga_7_stmicroelectronics_lps28dfwtr"
PACKAGE = "lps28dfwtr"
BOUNDS = [2.8, 2.8, 1.95]
PAGE = 42
MATERIALS = {
    "ceramic": ("plastic", [.116, .117, .134], .48),
    "housing": ("metal", [.72, .735, .76], .22),
    "termination": ("metal", [.72, .53, .21], .31),
    "gel": ("plastic", [.021, .018, .026], .24),
}


def solids():
    import cadquery as cq

    def plane(z):
        return cq.Workplane("XY", origin=(0, 0, z))

    def disc(z, r, h):
        return plane(z).circle(r).extrude(h)

    def ring(z, r, h):
        return plane(z).circle(r).circle(.79).extrude(h)

    for x, y, w, d in [(-1.125, 0, .35, 1.40), (1.125, 0, .35, 1.40), (0, 0, .9, .9)] + [
            (x, y, .90, .35) for x in (-.575, .575) for y in (-1.125, 1.125)]:
        pad = plane(0).center(x, y).rect(w, d).extrude(.02)
        if x == -1.125:
            pad = pad.edges("|Z and >X and >Y").chamfer(.125)
        yield "termination", pad.val()
    yield "ceramic", plane(.02).rect(2.8, 2.8).extrude(.23).edges("|Z").fillet(.044).val()
    plate = plane(.25).rect(2.54, 2.54).extrude(.26).edges("|Z").fillet(.4)
    lid = plate.cut(disc(.24, .79, .30)).union(ring(.51, 1.27, .19))
    lid = lid.union(ring(.70, .94, .875)).union(ring(1.575, 1.175, .375))
    yield "housing", lid.edges(">Z").fillet(.049).val()
    yield "gel", disc(.25, .79, .47).val()
