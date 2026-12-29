"""Display geometry in mm. See the definition for measured and estimated details."""
PART = "electronic_connector_displayport_full_size_surface_mount_20_pin_right_angle_gold_molex_47272_0001"
PACKAGE = "molex_47272_0001"
BOUNDS = [17.79, 14.89, 8.75]
PAGE = 1
MATERIALS = {
    'coating': ('plastic', [0.018, 0.019, 0.024], 0.39),
    'termination': ('metal', [0.7, 0.69, 0.66], 0.31),
    'finish': ('metal', [0.94, 0.61, 0.185], 0.245),
}


def solids():
    import cadquery as cq

    def box(x, y, z, w, d, h):
        return cq.Workplane("XY", origin=(x, y, z)).box(w, d, h, centered=(True, True, False))

    def disc(x, y, z, r, h):
        return cq.Workplane("XY", origin=(x, y, z)).circle(r).extrude(h)

    shell = box(0, 3.04, 2.1, 16.9, 14.1, 6.5).edges('|Y').fillet(.53)
    cavity = cq.Workplane('XZ', origin=(0, 6, 0)).polyline([
        (-8.05,4.16), (-6.41,2.52), (8.05,2.52), (8.05,8.17), (-8.05,8.17)
    ]).close().extrude(11)
    shell = shell.cut(cavity).cut(box(0, 8.35, 2, 15.9, 4, 5.8))
    for s in (-1, 1):
        for x in (1.74, 3.96, 6.06):
            shell = shell.cut(box(x*s, -.09, 8, .53, 3.1, 1))
        shell = shell.cut(box(2.85*s, -1.8, 8, 2.75, .8, 1))
        yield 'termination', box(2.85*s, -.68, 7.85, 1.7, 2.65, .31).edges('|X').fillet(.14).val()
        yield 'termination', box(8.56*s, -4.01, 3.1, .67, .58, 4.3).edges('|Z').fillet(.22).val()
        for y,d in ((.9,1), (7.68,1.5)):
            yield 'termination', box(s*8.25, y, 0, .32, d, 2.5).edges('<Z').chamfer(.1).val()
    yield 'termination', shell.val()
    yield 'termination', box(0, -4.02, 8.39, 14, .56, .36).edges('|X').fillet(.14).val()
    yield 'coating', box(0, 7.27, 2.1, 15.85, 2.53, 5.66).edges().fillet(.12).val()
    yield 'coating', box(0, 1.69, 4.92, 10.88, 8.65, 1.02).edges().fillet(.14).val()
    yield 'coating', disc(0, 0, .1, .6, 2.1).edges('<Z').chamfer(.11).val()
    for i in range(20):
        x = 5.5-.5*i
        yield 'finish', box(x, 1.65, 4.82 if i%2 else 5.94, .34, 7.9, .1).val()
        yield 'termination', box(x, 9.53, 2.1, .22, 2.12, .21).edges('|X').fillet(.07).val()
