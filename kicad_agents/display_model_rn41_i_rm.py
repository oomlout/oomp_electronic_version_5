"""Microchip DS50002280A pp. 1, 6. Chip antenna on right, pad 1 top right."""
PART = "electronic_module_bluetooth_class_1_microchip_rn41_i_rm"
PACKAGE = "rn41_i_rm"
BOUNDS = [25.8, 13.2, 2.1]
PAGE = 1
MARKING = dict(policy="verified_literal", text="RN41", maximum_width_mm=4.45,
               maximum_height_mm=1.36, physical_aspect=True, offset_x_mm=-2.9, offset_y_mm=-1.4)
INK = ("plastic", [.012, .013, .014], .44)
MATERIALS = {"carrier": ("plastic", [.018, .21, .065], .43),
             "coating": ("plastic", [.89, .89, .875], .49),
             "cover": ("metal", [.6, .57, .50], .33),
             "antenna": ("plastic", [.053, .067, .235], .39),
             "termination": ("metal", [.80, .49, .14], .31)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    base = box(0, 0, .025, 25.8, 13.2, .55)
    centres = [(3.1-i*1.2, side*6.6, 0, -side) for side in (-1, 1) for i in range(12)]
    centres.extend((-12.9, 6.6-y, 1, 0) for y in (2.5, 3.5, 4.8, 6, 7.2, 8.4, 9.7, 10.7))
    for x, y, dx, dy in centres:
        bore = cq.Workplane("XY", origin=(x, y, -.1))
        base = base.cut(bore.circle(.29).extrude(.85))
        pad = (x+dx*.4, y+dy*.4)
        land = box(*pad, 0, .8, .8, .025).union(box(*pad, .575, .8, .8, .025))
        via = bore.circle(.29).extrude(.85).intersect(box(*pad, 0, .8, .8, .60))
        yield "termination", land.union(via).cut(bore.circle(.26).extrude(.85)).val()
    yield "carrier", base.val()
    yield "cover", box(-2.85, 0, .60, 19.9, 12.16, 1.44).edges("|Z").fillet(.74).edges(">Z").fillet(.28).val()
    yield "coating", box(-2.85, 0, 2.04, 18.93, 11.3, .06).edges("|Z").fillet(.73).val()
    yield "antenna", box(11., .80, .60, 3., 8., .9).edges("|Z").fillet(.14).val()
    for y in (-2.55, 4.15):
        yield "cover", cq.Workplane("XY", origin=(11, y, 1.50)).circle(.52).extrude(.02).val()
