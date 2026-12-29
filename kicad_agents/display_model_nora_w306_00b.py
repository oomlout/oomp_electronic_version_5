"""NORA-W306-00B. UBX-22021117 R05 figures 2, 3, 5 and 9."""
PART = "electronic_module_wifi_bluetooth_u_blox_nora_w306_00b"
PACKAGE = "nora_w306_00b"
PAGE = 27
BOUNDS = [14.3, 10.4, 1.90]
MARKING = dict(policy="verified_literal", text="NORA-W306", maximum_width_mm=5.1,
               maximum_height_mm=.56, physical_aspect=True, rotation_degrees=90,
               offset_x_mm=1.04, offset_y_mm=-.32)
INK = ("plastic", [.008, .008, .009], .46)
MATERIALS = {"carrier": ("plastic", [.067, .22, .094], .43),
             "trace": ("plastic", [.025, .105, .071], .43),
             "coating": ("plastic", [.9, .9, .88], .55),
             "cover": ("metal", [.48, .46, .41], .36),
             "pin_indicator": ("plastic", [.80, .012, .021], .46),
             "termination": ("metal", [.82, .54, .15], .33)}


def lands():
    # Fig. 3 uses column F for X=0. Body centre is at +0.90.
    for i, (column, rows) in enumerate(zip("ABCDEFGHJKLM", (
        "123456789", "123456789", "1245689", "123789", "12345789",
        "12345789", "12345789", "123789", "12345789", "1235789", "19", "1289"
    ), strict=True)):
        x = (i-5)*1.1 if i <= 9 else (5.9 if i == 10 else 7.4)
        for r in rows:
            y = (5-int(r))*1.1
            if column in "EFGJ" and r in "45":
                y = .55 if r == "4" else -.55
            yield column+r, round(x, 3), round(y, 3)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    for _, x, y in lands():
        yield "termination", box(x-.90, -y, 0, .60, .60, .03).val()
    yield "carrier", box(0, 0, .03, 14.3, 10.4, .44).val()
    lid = box(-1.55, 0, .47, 10.38, 9.78, 1.37).edges("|Z").fillet(.22).edges(">Z").fillet(.18)
    for y in (-2.35, 0, 2.35):
        lid = lid.cut(box(-6.67, y, .45, .44, .48, .89))
    yield "cover", lid.val()
    yield "coating", box(-1.55, 0, 1.84, 8., 8., .05).edges("|Z").fillet(.54).val()
    yield "pin_indicator", cq.Workplane("XY", origin=(-4.52, -2.98, 1.89)).circle(.68).extrude(.01).val()
    path = [(3.65, .2), (5.55, .2), (5.55, 3.7), (6.32, 3.7), (6.32, -1.2)]
    trace = box(5.28, -2.1, .47, .64, 3.75, .006)
    for (x, y), (u, v) in zip(path, path[1:]):
        trace = trace.union(box((x+u)/2, (y+v)/2, .47, abs(x-u)+.39, abs(y-v)+.39, .006))
    yield "trace", trace.val()
    for x, y in [(4.55, -.35), (4.55, .55), (6., -.35), (6., .55),
                 (4.84, -2.97), (4.84, -4.26), (4.56, -3.61)]:
        yield "cover", box(x, y, .476, .59, .29, .23).edges("|Z").fillet(.03).val()
