"""HY-4P uncapped vertical header. Page 16 of the C161188 family sheet."""
PART = "electronic_connector_grove_2_mm_surface_mount_4_pin_vertical_boomele_hy_4p"
PACKAGE = "hy_4p"
BOUNDS = [12., 6.1, 8.1]
PAGE = 16
MATERIALS = {"housing": ("plastic", [.92, .89, .82], .34),
             "termination": ("metal", [.74, .71, .67], .24)}


def solids():
    import cadquery as cq

    def block(x, y, z, a, b, c):
        return cq.Workplane("XY", origin=(x, y, z)).box(a, b, c)

    shell = block(0, -.5, 4.125, 12, 5.1, 7.95)
    shell = shell.cut(block(0, -.5, 5.6, 9.9, 4.1, 6.6))
    shell = shell.cut(block(0, 1.77, 7.1, 7.1, .85, 2.8))
    for side in (-1, 1):
        shell = shell.cut(block(3.9*side, 1.85, 6.55, .75, 1.1, 3.3))
        shell = shell.cut(block(5.7*side, -.79, 5.3, .95, 2.25, 6.2))
        shell = shell.cut(block(5.98*side, -.79, 1.5, .5, 2.25, 3.2))
        shell = shell.cut(block(5.65*side, -.79, 7.85, 1.35, 5.3, 1.7))
        yield "termination", block(5.86*side, -.79, 1.94, .25, 2, 3.72).val()
        yield "termination", block(5.35*side, -.79, .125, 1.25, 2., .25).val()
    for x in (-3, -1, 1, 3):
        shell = shell.cut(block(x, .97, .54, .82, 2.9, 1.15))
        pin = block(x, -.2, 3.75, .5, .5, 6.9).faces(">Z").edges().chamfer(.17)
        pin = pin.union(block(x, 1.425, .25, .5, 3.25, .5))
        yield "termination", pin.val()
    yield "housing", shell.val()
