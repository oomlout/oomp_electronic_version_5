"""DS13754 Rev 8 figs 21, 22 and 28. C7 at upper left, A1 lower right."""
PART = "electronic_ic_sensor_time_of_flight_multizone_lga_16_stmicroelectronics_vl53l5cxv0gc_1"
PACKAGE = "vl53l5cxv0gc_1"
BOUNDS = [6.4, 3., 1.5]
PAGE = 24
MATERIALS = {
    "ceramic": ("plastic", [.016, .083, .039], .45),
    "coating": ("plastic", [.019, .020, .021], .46),
    "termination": ("metal", [.74, .58, .27], .31),
    "optic": ("metal", [.52, .32, .033], .19),
    "recess": ("plastic", [.007, .008, .009], .48),
    "legend": ("plastic", [.52, .55, .46], .52),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for sign in (-1, 1):
        for i in range(-3, 4):
            x, y = .75*i, sign*1.05
            land = box(x, y, 0, .5, .5, .018)
            if i == 3 and sign == -1:
                land = land.union(box(x+.15, y+.30, 0, .20, .10, .018))
            yield "termination", land.val()
        yield "termination", box(2.65*sign, 0, 0, .5, .5, .018).val()
    yield "termination", box(0, 0, 0, 2.316, 1.2, .018).val()
    # Text is only on the underside. Its precise placement inside the zone is illustrative.
    plane = cq.Plane(origin=(1.765, 0, .018), xDir=(0, 1, 0), normal=(0, 0, -1))
    word = cq.Workplane(plane).text("L5C-", .36, .004, font="Arial", combine=False)
    letters = word.val().Solids()
    if len(letters) != 4:
        raise ValueError("Check VL53L5CX underside font")
    for letter in letters:
        yield "legend", letter
    yield "ceramic", box(0, 0, .018, 6.2, 2.83, .252).val()
    body = box(0, 0, .27, 6.4, 3., 1.23)
    for sign in (-1, 1):
        body = body.cut(box(0, sign*1.50, .26, 3.42, .12, 1.26))
    body = body.edges("|Z").fillet(.025).edges(">Z").fillet(.022)
    for x, y, w, h in ((-2.63, .93, 1., 1.), (-1.71, -.115, .65, .65),
                       (.29, -.115, 2.14, 1.34), (2.29, -.115, .72, .80)):
        cut = box(x, y, 1.37, w, h, .16).edges("|Z").fillet(.058)
        body = body.cut(cut)
        if x == 2.29:
            yield "optic", cut.intersect(box(x, y, 1.37, w, h, .095)).val()
        else:
            yield "recess", cut.intersect(box(x, y, 1.37, w, h, .05)).val()
    yield "optic", cq.Workplane("XY", origin=(-1.71, -.115, 1.42)).circle(.255).extrude(.05).val()
    for x in (-.49, -.09, .34, .77, 1.08):
        yield "coating", box(x, -.115, 1.42, .065, 1.18, .068).val()
    yield "coating", body.val()
