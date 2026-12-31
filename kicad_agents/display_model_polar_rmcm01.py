"""39025074 display model. Polar Electro OEM Division RMCM-01 Receiver Component. PDF p. 1 product code 39025074 and photo, pp. 2–4 signal and positioning, pp. 5–7 electrical, oscillator and land pattern, p. 8 reflow."""
PART = "electronic_module_heart_rate_receiver_rmcm_01_polar_electro_39025074"
PACKAGE = "polar_rmcm01"
BOUNDS = [17.8, 15.3, 5.2]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.098, .099, .104], .49),
             "termination": ("metal", [.68, .67, .63], .30)}
MATERIALS["substrate"] = ("plastic", [.018, .17, .09], .33)
MATERIALS["legend"] = ("plastic", [.025, .023, .024], .52)
MATERIALS["termination"] = ("metal", [.80, .53, .18], .31)


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h, radius):
        return (cq.Workplane("XY").box(w, d, h).edges().fillet(radius)
                .translate((x, y, z + h/2)).val())

    def disc(x, y, z, radius, depth):
        return cq.Workplane("XY", origin=(x, y, z)).circle(radius).extrude(depth).val()


    # Photo orientation. Contacts 1–6 at the bottom run right to left.
    pcb = (cq.Workplane("XY", origin=(0, 0, .04)).polyline(
        [(-8.90,-6.58), (-7.83,-7.65), (8.90,-7.65), (8.90,7.65), (-8.90,7.65)])
        .close().extrude(.84).val())
    for side in (-1, 1):
        for i in range(6):
            if side == 1 and i == 4:
                continue
            x = (i-2.5)*2.54
            drill = disc(x, side*7.65, -.05, .39, 1.10)
            pcb = pcb.cut(drill)
            land = box(x, side*7.03, 0, 1.62, 1.24, .925, .018)
            yield "termination", land.cut(disc(x, side*7.65, -.05, .31, 1.10))
    yield "substrate", pcb
    case = (cq.Workplane("XY", origin=(0,0,.88)).rect(17.28,13.05).extrude(4.32)
            .edges("|Z").fillet(.74).edges(">Z").fillet(.26))
    recess = (cq.Workplane("XY", origin=(0,-2.49,4.74)).rect(16.28,6.85).extrude(.88)
              .edges("|Z").fillet(.98))
    yield "coating", case.cut(recess).edges(">Z").fillet(.09).val()
    text = (cq.Workplane("XY", origin=(0,-2.49,4.737))
            .text("RMCM01", 2.43, .026, font="Arial", combine=False).val().Solids())
    if len(text) != 6:
        raise ValueError("Inspect RMCM01 package text")
    for letter in text:
        yield "legend", letter
