"""Approximate, millimetre-scale display models for board references.

Use the intake render environment. No mesh files, images, KiCad masters or
manufacturer marking claims are produced. Dimensions below include projections.
"""
from pathlib import Path
from types import SimpleNamespace

import yaml

from kicad_agents.ranked_references import mappings, SAM

ROOT = Path(__file__).resolve().parents[1]
PALETTE = {
    "coating": ("plastic", [.022, .024, .028], .34),
    "ceramic": ("plastic", [.81, .78, .68], .41),
    "termination": ("metal", [.68, .67, .63], .29),
    "gold": ("metal", [.92, .56, .16], .23),
    "flex": ("plastic", [.52, .21, .025], .29),
    "terminal_green": ("plastic", [.28, .59, .16], .4),
    "glass": ("plastic", [.015, .031, .045], .11),
    "paper": ("plastic", [.72, .70, .64], .59),
    "red_mask": ("plastic", [.68, .008, .021], .32),
    "pcb": ("plastic", [.026, .132, .074], .4),
}
COLOURS = dict(red=[.78, .023, .01], green=[.012, .52, .08],
               yellow=[.93, .62, .013], blue=[.023, .09, .78])


def box(w, d, h, x=0, y=0, z=0, r=0):
    import cadquery as cq
    shape = cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))
    return shape.edges("|Z").fillet(r) if r else shape


def cylinder(radius, h, x=0, y=0, z=0, inner=0, plane="XY"):
    import cadquery as cq
    section = cq.Workplane(plane, origin=(x, y, z)).circle(radius)
    return (section.circle(inner) if inner else section).extrude(h)


def flex_panel(rank, dim):
    # Width, length, thickness, contacts. The tail exits on the short side.
    w, d, h, count = {
        360: (8.5, 8.5, 6., 24), 365: (36.7, 79, 1.1, 24), 374: (31.8, 37.4, 1.1, 24),
        382: (29.2, 59.2, 1.1, 24), 388: (29, 33, 2.4, 14), 713: (50, 69, 3.2, 37),
        936: (26, 50, 2.4, 30)
    }[rank]
    pitch = dim["contact_pitch"]
    span = (count - 1) * pitch
    assert abs(span - dim["contact_span"]) < .0001
    yield "flex", box(span + 1.5, 9, .14, y=-d/2-4.5, z=.16, r=.25)
    for i in range(count):
        yield "gold", box(.58*pitch, 2.5, .025, i*pitch-span/2, -d/2-7.6, .30)
    if rank == 360:
        yield "coating", box(w, d, 2, r=.3)
        yield "coating", cylinder(3.85, 2.8, z=2)
        yield "coating", cylinder(3.3, 1.2, z=4.8, inner=2.53)
        yield "glass", cylinder(2.52, .95, z=4.8).edges(">Z").fillet(.46)
    else:
        yield "coating", box(w, d, h-.12, r=.26)
        aw, ah = {365: (29, 66.9), 374: (27.6, 27.6), 382: (23.7, 48.5),
                  388: (25.9, 25.9), 713: (43, 57), 936: (23, 43)}[rank]
        yield "paper" if rank < 388 else "glass", box(aw, ah, .12, y=2 if rank == 936 else 1, z=h-.12, r=.18)


def coax(rank):
    yield "gold", box(7, 7, 7, y=3.5, z=-3.5, r=.2)
    # XZ normal points out toward -Y. Thread ridges are illustrative.
    yield "gold", cylinder(2.82, 8, inner=2.36, plane="XZ")
    for i in range(9):
        yield "gold", cylinder(3.15, .34, y=-.7-i*.705, inner=2.82, plane="XZ")
    yield "ceramic", cylinder(2.34, 6, inner=.6, plane="XZ")
    yield "gold", cylinder(.57, 7.35 if rank == 794 else 6, inner=0 if rank == 794 else .34, plane="XZ")
    for x in (-4, 4):
        yield "gold", box(1, 6.9, .52, x, 3.5)
    yield "gold", box(.7, 2, .35, y=8)


def snap(rank):
    flange = cylinder(3.5, .46, inner=1.04 if rank == 659 else 0)
    for x, y in ((0, 2.5), (0, -2.5), (2.5, 0), (-2.5, 0)):
        flange = flange.cut(cylinder(.48, 1, x, y, -.2))
    # Put seams at the four extrema so the studio mesh preserves the OD.
    flange = flange.edges(">Z").fillet(.09)
    for i in (-2, 2):
        for j in (-2, 2):
            yield "termination", flange.intersect(box(4, 4, 1, i, j, -.2))
    if rank == 659:
        yield "termination", cylinder(1.35, 1.5, z=-1.5, inner=1.04)
        yield "termination", cylinder(1.85, .52, z=.46, inner=1.04).edges(">Z").fillet(.12)
    else:
        yield "termination", cylinder(.77, .86, z=.46)
        yield "termination", cylinder(1, .88, z=1.32).edges(">Z").fillet(.31)


def audio(rank):
    if rank == 669:
        yield "coating", box(10, 9.8, 10, r=.28)
        yield "termination", cylinder(4.1, 9.4, -14.4, 0, 5, 3.65, "YZ")
        yield "ceramic", cylinder(3.64, 9.35, -14.35, 0, 5, 1.65, "YZ")
        for y in (-4.25, 4.25):
            yield "coating", cylinder(1, 1.6, -3.1, y, -1.6)
        for x, y in ((.2032, 0), (4.0302, -3.8016), (4.0302, 3.827)):
            yield "termination", box(.45, 1.42, 3, x, y, -3)
    else:
        yield "coating", box(9.4, 5, 5, 4.7, r=.16)
        yield "coating", cylinder(2.14, 2.5, -2.5, 0, 2.5, 1.34, "YZ")
        for x in (0, 4):
            yield "coating", cylinder(.54, 1, x, 0, -1)
        for x, y in ((5.9, -2.54), (5.95, 2.54), (1, -2.95), (1, 2.95)):
            yield "termination", box(.64, 1.18, .18, x, y)
        yield "termination", box(1.15, .64, .18, 9.97)


def socket_fpc():
    yield "ceramic", box(23.5, 4.9, 1.55, y=2.45, z=.18, r=.18)
    yield "coating", box(21, 2.4, .45, y=3.7, z=1.73, r=.14)
    for i in range(40):
        yield "gold", box(.24, 1.45, .18, .5*i-9.75, .18)
    for x in (-11.4, 11.4):
        yield "termination", box(1.8, 2, .18, x, 3.15)


def indicator():
    yield "coating", box(6.1, 9.02, 6.15, y=.7, r=.27)
    for x in (-1.27, 1.27):
        yield "termination", cylinder(.21, 3.3, x, 0, -3.3)
    yield "lens", cylinder(2.415, 3.5, y=8.71, z=3.15, plane="XZ").edges("<Y").fillet(.04).edges(">Y").fillet(2.32)


def tilt():
    import cadquery as cq
    tube = cq.Workplane("XY").circle(2.46).workplane(offset=8).circle(3.15).loft()
    tube = tube.cut(cylinder(2.05, 8.5, z=.25)).cut(cylinder(.75, 8, -4, 0, 2, plane="YZ"))
    for side in (-1, 1):
        yield "coating", tube.intersect(box(4, 8, 9, side*2, z=-.5))
    yield "termination", cq.Workplane("XY", origin=(0, 0, 2.10)).sphere(1.85)
    for x in (-4.064, 4.064):
        yield "glass", box(2.6, 3.8, 4.5, x=x, r=.65)
        for y in (-1.397, 1.397):
            yield "termination", box(.42, .42, 3, x, y, -3)


def usb():
    shell = box(12, 12, 4.5, -6, z=.35, r=.15).cut(box(13, 11.4, 3.9, -6, z=.65))
    for y in (-3, 3):
        shell = shell.cut(box(2.4, 2.1, 6, -6.2, y))
    yield "termination", shell
    yield "ceramic", box(5, 12, 4.5, 2.5, z=.35, r=.24)
    yield "ceramic", box(11, 11.2, 1.65, -5.5, z=.65)
    for y in (-3.5, -1.127, 1.127, 3.5):
        yield "gold", box(10.35, .86, .13, -5.175, y, 2.3)
        yield "termination", box(.36, .56, 3.35, 2.4, y, -3)
    for side in (-1, 1):
        yield "termination", box(1.2, .38, 3.35, 0, side*5.8, -3)
        yield "ceramic", cylinder(.5, 1.35, -.1, side*2.25, -1)


def sd():
    yield "coating", box(10.1, 2.35, 1.2, y=-1.825, z=.2, r=.14)
    yield "termination", box(11.25, 6, .2, z=1.4, r=.13)
    for side in (-1, 1):
        yield "termination", box(.26, 6, 1.2, x=side*5.495, z=.2)
        for y in (-2.225, 2.225):
            yield "termination", box(.86, 1.13, .2, side*5.1, y)
    for x in (3.85, 2.75, 1.65, .9, .2, -.55, -1.65, -2.75, -3.85):
        yield "gold", box(.39, 2, .20, x, -3.36)
        yield "gold", box(.39, 2.65, .20, x, .675, .44)


def header():
    front = box(60.4, 5.9, 4.5, y=-3, r=.17)
    holes = [(2*i-29, height) for i in range(30) for height in (1.25, 3.25)]
    yield "coating", front.faces(">Y").workplane(centerOption="CenterOfBoundBox").pushPoints(
        [(x, h-2.25) for x, h in holes]).rect(.94, .94).cutBlind(-2.5)
    for i in range(30):
        for y in (-5.45, -.85):
            yield "termination", box(.4, .4, 3, i*2-29, y, -3)


def gnss():
    yield "pcb", box(15.5, 15.5, 1, z=.1, r=.22)
    yield "ceramic", box(13.9, 13.9, 4.9, z=1.1, r=.72)
    yield "termination", box(11.6, 11.6, .3, z=6, r=.47)
    for s in (-1, 1):
        for k in range(-2, 3):
            yield "gold", box(1.8, 1.5, .1, s*6.6, k*1.9)
            yield "gold", box(1.5, 1.8, .1, k*1.9, s*6.6)


def rounded_spi_panel():
    # 948, unfolded for inspection. Hole to finger spacing follows DISP1.
    yield "coating", box(30, 37.5, 2.25, r=3.5)
    yield "glass", box(28, 32.6, .15, y=.95, z=2.25, r=3.5)
    tail = box(11.5, 11, .14, y=-24.25, z=.16, r=1.5)
    for x in (-5, 5):
        tail = tail.cut(cylinder(.5, .5, x, -24.75))
    yield "flex", tail
    for i in range(12):
        yield "gold", box(.4, 2, .025, 3.85-i*.7, -28.75, .30)


def mydaq_terminal():
    # JP2 nominal pin centres. The PCB staggers holes, not the connector tails.
    yield "terminal_green", box(7.7978, 76.99, 7.98, x=2.6289, z=3, r=.18)
    for i in range(20):
        y = (i - 9.5)*3.81
        finger = box(6.7056, 3.72, 5.6, x=-4.6228, y=y, z=3.8, r=.18)
        yield "terminal_green", finger.cut(box(5, 1.85, 2.2, x=-6, y=y, z=5.2))
        yield "termination", box(3.9, 1.45, .27, x=-5.46, y=y, z=5.35)
        yield "coating", cylinder(.42, .055, x=.4, y=y, z=11-.055)
        for x in (2.0828, 4.6228):
            yield "termination", box(.94, .43, 3, x=x, y=y)


def concentric_electret():
    # Split at the X and Y extrema so the tessellated can retains its full diameter.
    shell = cylinder(2, 1.5, z=.05, inner=1.77)
    for x in (-1.1, 1.1):
        for y in (-1.1, 1.1):
            yield "termination", shell.intersect(box(2.2, 2.2, 2, x=x, y=y))
    yield "coating", cylinder(1.77, 1.532, z=.05)
    yield "gold", cylinder(.8, .05)
    yield "gold", cylinder(1.94, .05, inner=1.25)
    for i in range(-6, 7):
        span = 2*(1.72**2-(i*.25)**2)**.5
        yield "coating", box(.033, span, .018, x=i*.25, z=1.582)


def sd_sniffer_edge():
    import cadquery as cq
    outline = [(-11.43, -16.51), (12.7, -16.51), (12.7, 17.78),
               (-7.62, 17.78), (-11.43, 13.97)]
    def layer(z, h):
        return cq.Workplane("XY", origin=(0, 0, z)).polyline(outline).close().extrude(h)
    yield "red_mask", layer(0, .025)
    yield "ceramic", layer(.025, 1.55)
    mask = layer(1.575, .025)
    for i, x in enumerate((-9.53, -6.7446, -4.195, -1.6, .93, 3.465, 6.03, 8.43, 10.43)):
        w = {0: 2, 7: 1.65, 8: 1.25}.get(i, 1.75)
        d = 6 if i else 5
        y = (12.03, 14.7134)[i] if i < 2 else 14.703
        mask = mask.cut(box(w+.1, d+.1, .2, x, y, 1.55))
        yield "gold", box(w, d, .06, x, y, 1.575)
    yield "red_mask", mask


def himax_camera_socket():
    yield "ceramic", box(14, 2.9, .26, z=.1, r=.08)
    yield "ceramic", box(13.4, 2.24, .32, y=-.33, z=.78, r=.06)
    yield "coating", box(12.05, .64, .54, y=1.11, z=.66, r=.05)
    for side in (-1, 1):
        yield "termination", box(1.1, 3.75, .1, x=side*6.75, y=.2)
        yield "ceramic", box(.82, 2.9, .84, x=side*6.59, z=.36, r=.065)
        yield "termination", box(.21, 2.4, .81, x=side*7, z=.1)
    for i in range(24):
        x = 5.75 - .5*i
        yield "termination", box(.22, 1.13, .1, x=x, y=1.42)
        yield "gold", box(.19, .35, .58, x=x, y=1.34, z=.1)
        for z in (.36, .72):
            yield "gold", box(.15, 2.18, .06, x=x, y=-.23, z=z)


def vertical_type_c():
    yield "coating", box(12, 4.84, 1.78, z=1.48, r=.31)
    for sign in (-1, 1):
        yield "coating", cylinder(.39, 1.13, x=sign*5.4, z=.35)
        for side in (-1, 1):
            yield "termination", box(1.24, .32, 3.45, x=4.225*side, y=2.02*sign)
        for i in range(8):
            yield "termination", box(.32, 1.36, .13, x=i-3.5, y=sign*1.22, z=1.35)
            yield "gold", box(.21, .035, 3.53, x=(i-3.5)*.5, y=sign*.36, z=5.71)
    shell = box(8.94, 3.28, 7.59, z=3.26, r=1.55)
    shell = shell.cut(box(8.38, 2.72, 8, z=3.21, r=1.28))
    for y in (-1.55, 1.55):
        shell = shell.cut(box(1.52, .7, 1.1, y=y, z=3.87, r=.12))
        for x in (-2.77, 2.77):
            yield "termination", box(1.08, .72, .42, x=x, y=y, z=3.26, r=.11)
    yield "termination", shell.edges(">Z").chamfer(.06)
    yield "coating", box(6.65, .69, 6.35, z=3.26, r=.24)


def eyespi_epaper():
    yield "coating", box(45.8, 69.3, .92, r=.28)
    yield "ceramic", box(45.55, 69.05, .08, z=.92, r=.24)
    yield "paper", box(38.192, 58.288, .1, x=-.096, y=1.934, z=1, r=.12)
    yield "flex", box(12.9, 10, .15, x=-.68, y=-39.65, z=.16, r=.18)
    for i in range(24):
        yield "gold", box(.29, 2.52, .03, x=5.75-.5*i-.68, y=-43.29, z=.31)


def micro_sim_fona():
    base = box(16.55, 17.8, .38, z=.1, r=.26)
    yield "coating", base
    for s in (-1, 1):
        yield "coating", box(1.32, 17.65, .96, x=s*7.58, z=.48, r=.15)
        yield "termination", box(.21, 16.45, 1.44, x=s*8.395)
        for y in (-7.1 if s<0 else -8.15, 8.6):
            yield "termination", box(1.28, 2.6 if y<0 else 1.04, .1, x=s*7.67, y=y)
    cover = box(17, 18.35, .21, y=-.325, z=1.44, r=.43)
    for i in (-1, 0, 1):
        for y in (-5.75, 2.42):
            cover = cover.cut(box(1.46, 2, .5, x=-1.14+i*2.54, y=y, z=1.37, r=.15))
            yield "gold", box(1.02, 3.9, .27, x=-1.14+i*2.54, y=y, z=.48, r=.22)
    for y in (-5.45, 3.68):
        cover = cover.cut(box(1.16, 6.21, .5, x=5.74, y=y, z=1.37, r=.25))
    yield "termination", cover
    for i in range(7):
        yield "termination", box(.53, 1.57, .1, x=-4.38+1.27*i, y=8.715)


def fabfm_encoder():
    yield "coating", cylinder(7.9,5.4,x=-2,y=0,z=12,plane="YZ")
    yield "termination", cylinder(8,1,x=3.4,z=12,plane="YZ")
    yield "termination", cylinder(3.73,6.9,x=4.4,z=12,inner=3,plane="YZ")
    shaft = cylinder(3,20,x=4.4,z=12,plane="YZ").edges(">X").chamfer(.25)
    yield "coating", shaft.cut(box(10,7,2,x=20,z=14))
    yield "termination", cylinder(1.5,2,x=4.4,z=6.4,plane="YZ")
    yield "coating", box(3,12,4.1,z=3.5,r=.27)
    for y in (-5,0,5):
        yield "termination", box(.4,.86,3.6,y=y,r=.09)
    for y in (-7.2,7.2):
        yield "termination", box(.48,1.33,10.8,x=-3.1,y=y)
        yield "termination", box(4.5,1.33,1.9,x=-1.09,y=y,z=10.45)


def ds_touch_socket():
    yield "ceramic", box(6.8, 3.8, .4, y=-.3, z=.11, r=.12)
    yield "ceramic", box(4.9, 3.7, .7, y=-.35, z=1.3, r=.09)
    yield "coating", box(8.5, .9, .65, y=1.75, z=1.22, r=.15)
    for side in (-1, 1):
        yield "termination", box(1.48, 2.5, .11, x=2.6*side, y=-.2)
        yield "ceramic", box(1.5, 3.6, 1.34, x=2.72*side, y=-.4, z=.51, r=.11)
        yield "coating", box(.78, 4.4, 1.29, x=3.86*side, y=-.25, z=.24, r=.11)
    for x in (-.75, -.25, .25, .75):
        yield "termination", box(.24, 1.33, .14, x=x, y=-2.635)
        yield "termination", box(.24, .26, 1.45, x=x, y=-2.31, z=.14)
        yield "termination", box(.19, 3.65, .16, x=x, y=-.35, z=.51)


def led_driver_switch():
    import cadquery as cq

    body = box(6.6, 5.4, 2.38, z=.11, r=.16)
    for i in range(4):
        x = (i - 1.5)*1.27
        body = body.cut(box(.86, 2.66, 1.1, x=x, z=1.55, r=.07))
        yield "ceramic", box(.76, 1.02, .84, x=x, y=-.58, z=1.56, r=.11)
        for side in (-1, 1):
            y = 3.28*side
            yield "gold", box(.4, .79, .14, x=x, y=side*3.605)
            yield "gold", box(.4, .14, .91, x=x, y=y, z=.14)
            yield "gold", box(.4, .65, .14, x=x, y=side*2.97, z=.91)
        yield "paper", cq.Workplane("XY", origin=(x,-1.99,2.49)).text(str(i+1), .92, .01)
    for x, c in ((-2.25, "O"), (-1.5, "N")):
        yield "paper", cq.Workplane("XY", origin=(x,1.99,2.49)).text(c, .92, .01)
    yield "coating", body


# Overall illustrated extents, including tails, tabs and leads.
SPECS = {
    986: (led_driver_switch, [6.6, 8, 2.5]),
    985: (ds_touch_socket, [8.5, 5.5, 2]),
    983: (fabfm_encoder, [27.74, 16, 19.998]),
    975: (micro_sim_fona, [17, 19, 1.65]),
    974: (eyespi_epaper, [45.8, 79.3, 1.1]),
    973: (vertical_type_c, [12, 4.84, 10.85]),
    972: (himax_camera_socket, [14.6, 3.75, 1.2]),
    967: (sd_sniffer_edge, [24.13, 34.29, 1.635]),
    953: (concentric_electret, [4, 4, 1.6]),
    952: (mydaq_terminal, [14.5034, 76.99, 11]),
    948: (rounded_spi_panel, [30, 48.5, 2.4]),
    936: (flex_panel, [26, 59, 2.4]),
    360: (flex_panel, [13, 17.5, 6]), 365: (flex_panel, [36.7, 88, 1.1]),
    374: (flex_panel, [31.8, 46.4, 1.1]), 382: (flex_panel, [29.2, 68.2, 1.1]),
    388: (flex_panel, [29, 42, 2.4]), 713: (flex_panel, [50, 78, 3.2]),
    641: (coax, [9, 17, 7]), 794: (coax, [9, 17, 7]),
    659: (snap, [7, 7, 2.48]), 660: (snap, [7, 7, 2.2]),
    # RCA locator posts project slightly beyond the nominal 9.8 mm housing.
    669: (audio, [19.4, 10.5, 13]), 736: (audio, [13.045, 7.08, 6]),
    682: (socket_fpc, [24.6, 5.445, 2.18]), 734: (indicator, [6.1, 12.52, 9.45]),
    744: (tilt, [10.728, 6.3, 11]), 761: (usb, [17, 12, 7.85]),
    766: (sd, [11.25, 7.36, 1.6]), 767: (header, [60.4, 5.9, 7.5]),
    853: (gnss, [15.5, 15.5, 6.3])
}



def ref_1030():
    # Adafruit's FPC1441609 sheet pp. 3-4. Unfolded tail, viewer on LCD side.
    # Positions of the display inset, support holes and flex shoulders estimated.
    yield "ceramic", box(32.20, 38.20, 2.51, r=.28)
    yield "coating", box(28.90, 33.50, .41, y=1.20, z=2.51, r=.08)
    yield "glass", box(26.40, 26.50, .09, y=3.00, z=2.92, r=.10)
    # Provide an offset neck and two pierced tabs as on the flex drawing.
    tail = box(27.92, 7.00, .14, y=-26.53, z=.22, r=.72)
    tail = tail.union(box(21.85, 4.36, .14, x=-3.035, y=-21.18, z=.22, r=.28))
    for x in (-13.15, 13.15):
        tail = tail.cut(cylinder(.47, .24, x=x, y=-27.75, z=.17))
    yield "flex", tail
    for i in range(16):
        yield "gold", box(.40, 1.78, .021, 6-.8*i, -29.09, .36, r=.025)


SPECS[1030] = (ref_1030, [32.20, 49.13, 3.01])


def ref_1066():
    # SparkFun TCT40-16-T-R p. 1. Nominal full lead length before trim.
    # Keep the rim split at the four tangents for exact tessellated bounds.
    rim = cylinder(8, 12, inner=7.15).edges(">Z").fillet(.27).edges("<Z").fillet(.18)
    for x in (-4, 4):
        for y in (-4, 4):
            yield "termination", rim.intersect(box(8, 8, 13, x, y))
    yield "coating", cylinder(7.15, 9.74)
    yield "coating", cylinder(7.15, 1.31, z=9.74, inner=6.65)
    yield "termination", cylinder(7.15, .63, z=11.05, inner=6.65)
    yield "termination", cylinder(2.3, .69, z=9.74).edges(">Z").fillet(.54)
    for i in range(-14, 15):
        span = 2*(6.69**2 - (.46*i)**2)**.5
        yield "coating", box(span, .09, .09, y=.46*i, z=11.14)
        yield "coating", box(.09, span, .09, x=.46*i, z=11.23)
    for x in (-5, 5):
        yield "termination", cylinder(.5, 10, x, 0, -10).edges("<Z").chamfer(.07)


SPECS[1066] = (ref_1066, [16, 16, 22])


def ref_1067():
    # SparkFun TCT40-16-T-R p. 1. Nominal full lead length before trim.
    # Keep the rim split at the four tangents for exact tessellated bounds.
    rim = cylinder(8, 12, inner=7.15).edges(">Z").fillet(.27).edges("<Z").fillet(.18)
    for x in (-4, 4):
        for y in (-4, 4):
            yield "termination", rim.intersect(box(8, 8, 13, x, y))
    yield "coating", cylinder(7.15, 9.74)
    yield "coating", cylinder(7.15, 1.31, z=9.74, inner=6.65)
    yield "termination", cylinder(7.15, .63, z=11.05, inner=6.65)
    yield "termination", cylinder(2.3, .69, z=9.74).edges(">Z").fillet(.54)
    for i in range(-14, 15):
        span = 2*(6.69**2 - (.46*i)**2)**.5
        yield "coating", box(span, .09, .09, y=.46*i, z=11.14)
        yield "coating", box(.09, span, .09, x=.46*i, z=11.23)
    for x in (-5, 5):
        yield "termination", cylinder(.5, 10, x, 0, -10).edges("<Z").chamfer(.07)


SPECS[1067] = (ref_1067, [16, 16, 22])



def ref_1004():
    # Adafruit 330, 2.8-inch commercial assembly. Housing dimensions are
    # estimates from 330-03.jpg scaled against its 50 x 45 mm Microtouch PCB.
    yield "ceramic", box(49, 69, 2.64, r=.61)
    yield "coating", box(47.5, 65.5, .42, y=.55, z=2.64, r=.29)
    yield "glass", box(42.67, 56.90, .14, y=1.35, z=3.06, r=.16)
    # Contact order and tab widths illustrate the board interface only.
    yield "flex", box(40.9, 9, .15, y=-39, z=.2, r=.24)
    for i in range(37):
        yield "gold", box(.6, 3, .025, i-18, -41.91, .35, r=.06)


SPECS[1004] = (ref_1004, [49, 78, 3.2])



def ref_1036():
    yield "coating", box(35.56, 40.132, 2.88, r=.42)
    yield "glass", box(27.94, 26.924, .12, y=-3.048, z=2.88, r=.21)
    yield "flex", box(5.08, .5842, .15, x=8.001, y=20.3581, z=.65)
    yield "coating", box(5.08, 5.08, 1.18, x=8.001, y=23.1902, z=.13, r=.16)
    for side in (-1, 1):
        for j in range(5):
            yield "gold", box(1.6, .3, .13, 8.0264 + 2.567*side, 22.241+side*(-.004)+j*.5)


SPECS[1036] = (ref_1036, [35.56, 45.7962, 3.])


def ref_1000():
    import cadquery as cq
    yield "coating", box(30.8, 15.65, 12.5, y=-1.825, r=.54)
    yield "termination", box(30.8, .35, 12.5, y=6.175, r=.1)
    for x in (-12.5, 12.5):
        yield "termination", cylinder(2.29, 4.8, x, 11.15, 6.25, 1.34, "XZ")
        yield "termination", cylinder(1.4, 3, x, -5.08, -3, .65)
    def shroud(inset):
        w = 8.128-inset
        h = 4.4-inset
        points = [(-w, h), (w, h), (w-1.32, -h), (1.32-w, -h)]
        return cq.Workplane("XZ", origin=(0, 12.587, 6.25)).polyline(points).close().extrude(6.237).edges("|Y").fillet(1)
    yield "termination", shroud(0).cut(shroud(.31))
    insert = shroud(.36)
    for r in range(3):
        for i in range(5):
            x = 2.29*i - (5.46 if r == 1 else 4.32)
            yield "termination", cylinder(.32, 3, x, 2.54*r-7.62, -3)
            insert = insert.cut(cylinder(.52, 4, x, 12.8, 8.54-r*2.29, plane="XZ"))
    yield "coating", insert


SPECS[1000] = (ref_1000, [30.8, 22.237, 15.5])



def ref_1006():
    shell = box(21.4, 6.05, 3.1, y=3.6, r=.31)
    yield "termination", shell.cut(box(20.7, 6.1, 2.64, y=3.6, z=.23, r=.24))
    yield "coating", box(20.6, 1.2, 2.64, y=1.4, z=.23)
    yield "coating", box(16, 4, .57, y=4, z=1.04, r=.12)
    for i in range(30):
        x = .5*i-7.25
        yield "termination", box(.33, 1.75, .13, x)
        yield "gold", box(.29, 3.85, .06, x, 3.925, 1.61)
    for side in (-1, 1):
        yield "termination", box(1.7, 2.05, .16, side*11.5, 2.475)
        yield "coating", cylinder(.48, 1.15, side*6.25, 2.125, -1.15)
        yield "termination", cylinder(.55, 1.15, side*10.825, 5.025, -1.15)


SPECS[1006] = (ref_1006, [24.7, 7.5, 4.25])


def ref_1016():
    yield "coating", box(27, 13, 12, y=6.5, r=.51)
    for x in (-7, 7):
        yield "termination", cylinder(4.175, 8.2, x, 0, 6, 3.48, "XZ")
        yield "ceramic" if x < 0 else "red_mask", cylinder(3.46, 8.1, x, 0, 6, 1.72, "XZ")
        yield "termination", cylinder(1.69, 7.6, x, 0, 6, 1.44, "XZ")
        yield "termination", box(1.75, .49, 3.5, x, 5.5, -3.5)
        yield "termination", box(.79, .39, 3.5, x+4, 10.25, -3.5)


SPECS[1016] = (ref_1016, [27, 21.2, 15.5])


def ref_1015():
    board = box(56, 65, 1.6, r=1.6)
    for x, y in ((0, 30), (-17, -30), (17, -30)):
        board = board.cut(cylinder(1.25, 2, x, y, -.2))
    for x, ys in ((-23, (-19, -15, 17, 19)), (23, (-19, -7, 17, 19))):
        for y in ys:
            board = board.cut(cylinder(.6, 2, x, y, -.2))
        for y in (16, 18, 20, *range(-20, -12 if x < 0 else -4, 2)):
            for offset in (-2.15, 2.15):
                yield "gold", box(2.7, .8, .035, x+offset, y, 1.6)
    yield "pcb", board


SPECS[1015] = (ref_1015, [56, 65, 1.635])


def ref_1021():
    pcb = box(40, 30, 1.6, y=3.4)
    for x in (-18, 18):
        pcb = pcb.union(box(4, 5.4, 1.6, x, -14.3))
        for y in (-15, 15):
            pcb = pcb.cut(cylinder(1, 2, x, y, -.2))
    for i in range(8):
        for y in (13.73, 16.27):
            x = -7.62+i*2.54
            pcb = pcb.cut(cylinder(.5, 2, x, y, -.2))
            yield "gold", cylinder(.889, .035, x, y, 1.6, .5)
    yield "pcb", pcb
    yield "coating", box(36, 23.2, 7.2, z=1.6, r=.51)
    yield "glass", box(30.4, 13.9, .3, z=8.8, r=.15)


SPECS[1021] = (ref_1021, [40, 35.4, 9.1])


def ref_1003():
    yield "coating", box(6, 4.2, 1.45, x=.1, z=.17, r=.18)
    yield "termination", box(5.9, 4.1, .23, x=.1, z=1.62, r=.18)
    yield "ceramic", box(2.2, .8, 1.07, y=2.5, z=.34, r=.12)
    for x in (-2.85, 3.05):
        yield "termination", box(1.7, 3.4, .17, x, r=.07)


SPECS[1003] = (ref_1003, [7.6, 5, 1.85])


def ref_1020():
    body = cylinder(4, 1.5, z=.28).intersect(box(7.2, 9, 2))
    for x in (-2, 2):
        yield "termination", body.intersect(box(4, 9, 2, x=x))
    yield "ceramic", cylinder(3.56, .87, z=1.78)
    yield "glass", cylinder(2.75, 2.75, z=2.65).edges(">Z").fillet(2.62)
    for x in (-5, 5):
        for y in (-1.5, 1.5):
            yield "termination", box(4, 1.55, .28, x, y, r=.23)


SPECS[1020] = (ref_1020, [14, 8, 5.4])


def ref_1024():
    shell = box(11.303, 7.366, 2.38, z=.17, r=.23).edges(">Z").chamfer(.19)
    yield "coating", shell.cut(cylinder(.41, .25, -4.7, -2.74, 2.41))
    for i in range(9):
        for side in (-1, 1):
            x = 1.27*i-5.08
            foot = box(.43, .85, .19, x, side*4.775)
            leg = foot.union(box(.43, .2, 1.15, x, side*4.35, .085))
            yield "termination", leg.union(box(.43, .77, .19, x, side*4.065, 1.17))


SPECS[1024] = (ref_1024, [11.303, 10.4, 2.55])


def model(rank, key):
    func, bounds = SPECS[rank]
    folder = "parts_source" if key == SAM else "config/zcode_part_details"
    part = yaml.safe_load((ROOT / folder / key / "working.yaml").read_bytes())
    args = (rank, part["dimensions_mm"]) if func is flex_panel else (
        (rank,) if func in (audio, coax, snap) else ())
    solids = [(role, shape.val()) for role, shape in func(*args)]
    palette = dict(PALETTE)
    if func is indicator:
        palette["lens"] = ("lens", COLOURS[part["electrical"]["colour"]], .21)
    return SimpleNamespace(PART=key, PACKAGE=key, BOUNDS=bounds,
                           MATERIALS={role: palette[role] for role, _ in solids},
                           solids=lambda: iter(solids))


def main():
    from kicad_agents.display_drawing_studio import geometry
    for batch in ("301_600", "601_1100"):
        for rank, entries in mappings(ROOT / "queue" / batch).items():
            for key in entries:
                item = model(int(rank), key)
                _, low, high, counts = geometry(item)
                print(rank, key, (high - low).round(3), sum(counts.values()), flush=True)


if __name__ == "__main__":
    main()
