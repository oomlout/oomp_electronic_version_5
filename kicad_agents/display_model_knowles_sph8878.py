"""SPH8878LR5H-1, page 6, +Y towards outputs. Traceability codes omitted."""
PART = "electronic_sensor_microphone_analog_bottom_port_lga_6_knowles_sph8878lr5h_1"
PACKAGE = "sph8878lr5h_1"
PAGE = 6
BOUNDS = [2.65, 3.50, 1.26]
MATERIALS = {
    "ceramic": ("plastic", [.165, .064, .033], .50),
    "coating": ("metal", [.80, .58, .33], .40),
    "termination": ("metal", [.89, .65, .22], .24),
    "index": ("plastic", [.079, .062, .052], .50),
}


def solids():
    import cadquery as cq

    def plane(z, x=0, y=0):
        return cq.Workplane("XY", origin=(x, y, z))

    base = plane(.01).rect(2.65, 3.50).extrude(.24)
    bore = plane(0, 0, -.71).circle(.325/2).extrude(.3)
    yield "ceramic", base.cut(bore).val()
    cap = (plane(.25).rect(2.432, 3.282).extrude(1.01)
           .edges("|Z").fillet(.279).edges(">Z").fillet(.25))
    dot = plane(1.255, -.67, .99).circle(.069).extrude(.005)
    yield "index", dot.val()
    yield "coating", cap.cut(dot).val()
    for x in (-.8175, .8175):
        for y, h in ((1.344, .482), (.5415, .523)):
            yield "termination", plane(0, x, y).rect(.685, h).extrude(.01).val()
    yield "termination", plane(0, 0, .953).circle(.20).extrude(.01).val()
    yield "termination", plane(0, 0, -.71).circle(1.625/2).circle(1.025/2).extrude(.01).val()
