"""RXEF025. Maximum body and minimum free tail. Seating plane at Z 7.6."""
PART = "electronic_fuse_radial_5_08_mm_resettable_0_25_amp_72_volt_littelfuse_rxef025"
PACKAGE = "rxef025"
PAGE = 5
BOUNDS = [7.4, 3., 20.3]
MATERIALS = {
    "coating": ("plastic", [.78, .365, .056], .48),
    "termination": ("metal", [.73, .70, .67], .31),
    "legend": ("plastic", [.225, .043, .028], .57),
}


def solids():
    import cadquery as cq

    def wire(a, b, r):
        delta = cq.Vector(*b).sub(cq.Vector(*a))
        return cq.Solid.makeCylinder(r, delta.Length, a, delta)

    disc = cq.Workplane("XZ", origin=(0, 1.5, 16.6)).moveTo(3.7, 0)
    for xy in [(0, 3.7), (-3.7, 0), (0, -3.7), (3.7, 0)]:
        disc = disc.radiusArc(xy, -3.7)
    shell = disc.close().extrude(2.989, clean=False).edges("not |Y").fillet(.79).val()
    shell.mesh(.008, .064)
    yield "coating", shell
    face = cq.Workplane("XZ", origin=(0, -1.488, 17.32))
    yield "legend", face.text("X25", 1.52, .012, font="Arial", kind="bold", combine=False).val()
    for s in (-1, 1):
        def p(x, z):
            return (s*x, s*.43 if z >= 11.1 else 0., z)

        points = [p(2.54, 0), p(2.54, 7.6), p(1.64, 8.24), p(1.64, 8.83),
                  p(2.54, 9.5), p(2.54, 11.1), p(2.54, 12.7), p(1.43, 14.3)]
        for i, (a, b) in enumerate(zip(points, points[1:])):
            dipped = i >= 5
            r = .55 if dipped else .255
            role = "coating" if dipped else "termination"
            yield role, wire(a, b, r)
            if i:
                yield role, cq.Solid.makeSphere(r, a, angleDegrees1=-90)
