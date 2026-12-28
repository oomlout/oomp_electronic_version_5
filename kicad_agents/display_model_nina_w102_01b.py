"""UBX-17065507 R17 Figs. 2, 7 and 20. Display antenna right, pad 1 lower left."""
PART = "electronic_module_wifi_bluetooth_u_blox_nina_w102_01b"
PACKAGE = "nina_w102_01b"
BOUNDS = [14., 10., 3.8]
PAGE = 48
MARKING = dict(policy="verified_literal", text="NINA-W102", maximum_width_mm=5.65,
               maximum_height_mm=.76, physical_aspect=True, rotation_degrees=90,
               offset_x_mm=.85)
INK = ("plastic", [.008, .008, .009], .46)
MATERIALS = {"carrier": ("plastic", [.026, .14, .067], .42),
             "coating": ("plastic", [.87, .87, .846], .55),
             "cover": ("metal", [.62, .60, .55], .32),
             "pin_indicator": ("plastic", [.71, .012, .021], .46),
             "termination": ("metal", [.82, .54, .15], .33)}


def lands():
    # Datasheet top view, antenna down. Name the 12 unnumbered grounds locally.
    for i in range(10):
        yield i+1, -4.125, i-6.2, 1.15, .70
        yield 25-i, 4.125, i-6.2, 1.15, .70
    for i in range(5):
        yield 11+i, i-2, 2.725, .70, 1.15
        yield 30-i, i-2, -6.125, .70, 1.15
    for i in range(6):
        yield 31+i, 1.1*i-2.75, -4.75, .7, .7
    n = 1
    for j in (3, 2, 1, 0):
        for i in ((0, 1, 2, 3) if j % 2 else (1, 2)):
            yield f"G{n}", 1.15*i-1.72, 1.15*j-3.42, .7, .7
            n += 1


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for _, x, y, w, d in lands():
        yield "termination", box(y, x, 0, d, w, .03).val()
    yield "carrier", box(0, 0, .03, 14., 10., .77).val()
    yield "cover", box(-1.8, 0, .80, 9.7, 9.48, 1.4).edges("|Z").fillet(.24).edges(">Z").fillet(.21).val()
    yield "coating", box(-1.8, 0, 2.20, 7.5, 7.5, .04).edges("|Z").fillet(.21).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-4.8, -3., 2.24)).circle(.46).extrude(.008).val()
    # Formed PIFA with slot and folded end contacts, illustrative bends.
    plate = box(5.1, 0, 3.61, 3.8, 10., .19).cut(box(5.32, -.77, 3.58, .78, 8.53, .28))
    for sign in (-1, 1):
        for x in (3.72, 6.38):
            plate = plate.union(box(x, sign*4.905, .8, .96, .19, 2.83))
    yield "cover", plate.val()
