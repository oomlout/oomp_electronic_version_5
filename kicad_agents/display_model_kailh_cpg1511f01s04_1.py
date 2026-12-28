"""Kailh BOX Red, switch unpressed. X positive toward the two terminals."""
PART = "electronic_switch_keyboard_mx_compatible_linear_red_kailh_cpg1511f01s04_1"
PACKAGE = "kailh_cpg1511f01s04_1"
BOUNDS = [15.60, 13.95, 18.30]
PAGE = 1
MARKING = dict(policy="verified_literal", text="Kailh", maximum_width_mm=5.70,
               maximum_height_mm=.93, rotation_degrees=90, offset_x_mm=4.36)
INK = ("lens", [.85, .84, .81], .35)
MATERIALS = {
    "ceramic": ("plastic", [.79, .79, .77], .41),
    "termination": ("metal", [.87, .64, .31], .25),
    "coating": ("lens", [.66, .67, .67], .15),
    "lens": ("lens", [.69, .70, .72], .17),
    "pin_indicator": ("plastic", [.72, .025, .009], .28),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x,y,z)).box(w,d,h,centered=(True,True,False))

    def rounded(w, r, z, h):
        return box(0,0,z,w,w,h).edges("|Z").fillet(r)

    # PCB at 3.30 mm. Pin 1 is at the right, nearest the viewer.
    for x, y, width, z in ((5.08, -2.54, .74, .45), (2.54, 3.81, .86, 0)):
        yield "termination", box(x,y,z,.20,width,3.8-z).edges("<Z").chamfer(.085).val()
    yield "ceramic", cq.Workplane("XY", origin=(0,0,1.90)).circle(1.925).extrude(1.40).edges("<Z").fillet(.13).val()
    well = box(-5.53,0,3,1.84,8.65,12)
    base = rounded(13.95,.45,3.30,4.82).cut(well)
    for side in (-1, 1):
        base = base.cut(box(0,6.85*side,4.05,8.35,.76,4.22))
        latch = box(side*7.20,0,6.44,.47,4.18,1.63).edges("|Y").fillet(.15)
        base = base.union(latch)
    yield "ceramic", base.val()
    lip = box(0,0,8.12,15.60,13.95,.93).edges("|Z").fillet(.37)
    shell = (cq.Workplane("XY", origin=(0,0,9.05)).rect(15.48,13.88)
             .workplane(offset=5.45).rect(10.45,10.34).loft().edges(">Z").fillet(.24))
    opening = rounded(7.42,.44,8.01,7.)
    cover = lip.union(shell).cut(opening).cut(well)
    yield "coating", cover.val()
    for side in (-1,1):
        clip = box(0,side*6.64,4.60,7.60,.52,3.52).cut(box(0,side*6.64,5.39,5.24,.85,1.95))
        yield "lens", clip.edges("|Y").fillet(.14).val()
    stem = rounded(6.84,.46,8.12,10.18).cut(rounded(6.12,1.05,14.37,4.30))
    key = box(0,0,14.37,4.,1.10,3.93).union(box(0,0,14.37,1.30,4.,3.93))
    yield "pin_indicator", stem.union(key).edges(">Z").fillet(.075).val()
