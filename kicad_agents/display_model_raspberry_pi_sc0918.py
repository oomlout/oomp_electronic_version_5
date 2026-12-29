"""Pico W Rev3 display assembly, Raspberry Pi figures 1, 3 and 14. USB toward +Y."""
PART = "electronic_module_microcontroller_rp2040_raspberry_pi_sc0918"
PACKAGE = "pico_w_rev3"
BOUNDS = [21., 52.3, 3.7]
PAGE = 4
MATERIALS = {
    "coating": ("plastic", [.008, .155, .067], .32),
    "termination": ("metal", [.88, .53, .12], .29),
    "tin": ("metal", [.64, .64, .61], .33),
    "mould": ("plastic", [.022, .023, .025], .46),
    "ceramic": ("plastic", [.53, .34, .16], .48),
    "ink": ("plastic", [.88, .88, .81], .45),
}


def solids():
    import math

    import cadquery as cq

    def box(x, y, z, dx, dy, dz):
        return cq.Workplane("XY").box(dx, dy, dz).translate((x, y, z + dz / 2))

    def layer(x, y, z=1):
        return cq.Workplane("XY", origin=(x, y, z))

    pcb = box(0, 0, 0, 21, 51, 1).edges("|Z").fillet(.54)
    holes = []
    mounts = [(s * 5.7, t * 23.5) for s in (-1, 1) for t in (-1, 1)]
    for x, y in mounts:
        yield "termination", layer(x, y).circle(1.6).circle(1.05).extrude(.025).val()
    for s in (-1, 1):
        for i in range(20):
            y = 24.13 - i * 2.54
            holes.extend([(s * 8.89, y), (s * 10.5, y)])
            pad = box(s * 9.28, y, 1, 2.44, 1.62, .025).edges("|Z").fillet(.32)
            for x in (s * 8.89, s * 10.5):
                pad = pad.cut(layer(x, y, .9).circle(.5).extrude(.2))
            yield "termination", pad.val()
    for i in range(3):
        x, y = .5841 + 2.54 * i, -5.7
        holes.append((x, y))
        ring = layer(x, y)
        ring = ring.circle(.86) if i else ring.rect(1.72, 1.72)
        yield "termination", ring.circle(.5).extrude(.025).val()
    pcb = pcb.faces(">Z").workplane().pushPoints(holes).hole(1)
    pcb = pcb.faces(">Z").workplane().pushPoints(mounts).hole(2.1)
    yield "coating", pcb.val()

    # RP2040 and CYW43439 shield.
    chip = box(0, 1, 1, 7, 7, .9).edges(">Z").chamfer(.12)
    yield "mould", chip.cut(layer(-2.8, 3.8, 1.84).circle(.22).extrude(.1)).val()
    yield "tin", box(0, -12.8, 1, 12.2, 10.3, 1.65).edges("|Z").fillet(.23).edges(">Z").fillet(.14).val()
    for s in (-1, 1):
        trace = [(0, -21.5), (s * 4.5, -21.5), (s * 1.6, -24.8), (0, -24.8)]
        for (x, y), (u, v) in zip(trace, trace[1:]):
            bar = box(0, 0, 1, math.hypot(u-x, v-y), .25, .02)
            yield "coating", bar.rotate((0, 0, 0), (0, 0, 1), math.degrees(math.atan2(v-y, u-x))).translate(((x+u)/2, (y+v)/2, 0)).val()

    # USB shell with recessed tongue, tactile switch and power components.
    case = box(0, 23.9, 1, 7.8, 5.8, 2.7).edges("|Y").fillet(.35)
    bore = box(0, 25.5, 1.22, 7.36, 4, 2.26).edges("|Y").fillet(.2)
    yield "tin", case.cut(bore).val()
    yield "mould", box(0, 24.9, 1.74, 4.5, 3, .54).val()
    for i in range(-2, 3):
        yield "termination", box(i * .65, 25, 2.28, .25, 2.6, .06).val()
    yield "tin", box(-3.35, 13.05, 1, 3.3, 4.4, 1.2).edges("|Z").fillet(.25).val()
    yield "ink", layer(-3.35, 13.05, 2.2).slot2D(3, 2.2, 90).extrude(.45).val()
    yield "tin", box(-4.7, -5, 1, 3.2, 2.5, .78).edges("|Z").fillet(.22).val()
    for x, y, w, d in [(2.32, 14, 4, 3.3), (6, 14, 2.25, 2.7), (-3.4, 8.2, 3, 2)]:
        yield "mould", box(x, y, 1, w, d, 1).edges(">Z").chamfer(.08).val()
    for x, y in [(1.7, 8.52), (1.7, 10.2), (1.7, 17.45), (-5.95, 20)]:
        yield "tin", box(x, y, 1, 2.4, 1.15, .74).val()
        yield "ceramic", box(x, y, 1, 1.55, 1.17, .8).val()
    for x, y, label in [(-7, -4.9, "Raspberry Pi Pico W © 2022"), (-6, 12.9, "BOOTSEL"),
                        (3.1, -3.1, "DEBUG"), (0, 19.6, "USB"), (-4.34, 19.55, "LED")]:
        face = layer(x, y, 1).transformed(rotate=(0, 0, 90 if x < -5 else 0))
        for glyph in face.text(label, .84, .016, font="Arial", kind="bold", combine=False).val().Solids():
            yield "ink", glyph
