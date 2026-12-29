"""SHT15, v5 Fig. 1. Four SMD positions per side below two extra NC notches."""
PART = "electronic_ic_sensor_humidity_temperature_lcc_8_sensirion_sht15"
PACKAGE = "sensirion_sht15"
PAGE = 1
BOUNDS = [4.93, 7.47, 2.50]
MARKING = dict(policy="verified_literal", text="15", maximum_width_mm=1.29,
               maximum_height_mm=.98, physical_aspect=True, offset_y_mm=-1.34)
INK = ("plastic", [.78, .74, .66], .48)
MATERIALS = {"coating": ("plastic", [.022, .020, .022], .51),
             "pcb": ("plastic", [.225, .145, .071], .47),
             "cap": ("plastic", [.028, .03, .038], .33),
             "vent": ("plastic", [.004, .003, .004], .62),
             "termination": ("metal", [.94, .59, .21], .26)}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    pcb = box(0, 0, .025, 4.93, 7.47, .75)
    for sign in (-1, 1):
        x = sign*2.465
        for n in range(5):
            y = 3.175 - n*1.27
            notch = cq.Workplane("XY", origin=(x, y, -.01)).circle(.268).extrude(.83)
            if n == 0:
                pcb = pcb.cut(notch)
                continue
            edge = box(x-sign*.535, y, 0, 1.07, .8, .025)
            edge = edge.union(box(x-sign*.29, y, .775, .58, .8, .025))
            ring = cq.Workplane("XY", origin=(x, y, 0)).circle(.30).extrude(.8)
            ring = ring.intersect(box(x-sign*.2, y, 0, .4, .8, .8))
            pcb = pcb.cut(ring)
            yield "termination", edge.union(ring).cut(notch).val()
    yield "pcb", pcb.val()
    cap = box(0, .70, .775, 3.3, 4.17, 1.725).edges("|Z").fillet(.14).edges(">Z").fillet(.12)
    opening = box(0, 1.89, .78, 2., .6, 1.84).edges("|Z").fillet(.12)
    yield "vent", box(0, 1.89, .78, 2., .6, .11).edges("|Z").fillet(.12).val()
    resin = cq.Workplane("XY", origin=(0, -1.32, .775)).circle(1.57).extrude(1.59)
    resin = resin.edges(">Z").fillet(.76)
    yield "coating", resin.val()
    yield "cap", cap.cut(opening).cut(resin).val()
