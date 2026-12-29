"""4UCON 19269 B2 sheet 1. Mouth to the left, Z=0 at the PCB."""
PART = "electronic_connector_audio_jack_3_5_mm_trs_dual_switch_right_angle_surface_mount_4ucon_19269"
PACKAGE = "4ucon_19269"
BOUNDS = [19, 8.2, 5.8]
PAGE = 1
MATERIALS = {"coating": ("plastic", [.017, .018, .020], .40),
             "termination": ("metal", [.75, .73, .69], .26)}


def solids():
    import cadquery as cq

    def block(x, y, z, a, b, c):
        return cq.Workplane("XY").box(a, b, c).translate((x, y, z))

    def axis(x):
        return cq.Workplane("YZ", origin=(x, 0, 2.5))

    body = block(7.25, 0, 2.5, 14.5, 6, 5).edges().fillet(.08)
    lip = axis(-2.5).circle(2.45).extrude(2.6).edges("<X").fillet(.10)
    body = body.union(lip).cut(axis(-2.6).circle(1.8).extrude(14))
    for x, sign, width in [(2.4, -1, 1), (11.7, -1, 1.5), (4.3, 1, 1), (1.5, 1, .8)]:
        body = body.cut(block(x, sign*3, 1, width+.18, .6, 2.5))
        yield "termination", block(x, sign*3.4, .14, width, 1.4, .28).edges("|Z").fillet(.10).val()
        yield "termination", block(x, sign*2.84, 1.12, width, .28, 1.68).val()
    yield "coating", body.val()
    for x in (3.5, 10.5):
        post = cq.Workplane("XY", origin=(x, 0, -.8)).circle(.75).extrude(.8)
        yield "coating", post.edges("<Z").chamfer(.10).val()
    yield "termination", block(15.5, .75, .14, 2, 1.5, .28).edges("|Z").fillet(.12).val()
