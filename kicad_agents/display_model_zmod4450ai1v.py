"""Renesas LGG12D1, standard lid. Bottom row begins at pin one."""
PART = "electronic_ic_sensor_gas_refrigeration_lga_12_renesas_zmod4450ai1v"
PACKAGE = "lgg12d1"
BOUNDS = [3., 3., .7]
PAGE = 22
MATERIALS = {
    "substrate": ("plastic", [.023, .024, .027], .39),
    "lid": ("metal", [.52, .50, .47], .33),
    "termination": ("metal", [.77, .46, .13], .32),
    "interior": ("plastic", [.007, .007, .008], .55),
}


def solids():
    import cadquery as cq

    def plane(z):
        return cq.Workplane("XY", origin=(0, 0, z))

    yield "substrate", plane(.025).rect(3, 3).extrude(.105).val()
    lid = plane(.13).rect(2.8, 2.8).extrude(.57).edges("|Z").fillet(.24)
    lid = lid.edges(">Z").fillet(.20)
    yield "lid", lid.cut(plane(.46).center(.8, .75).circle(.15).extrude(.27)).val()
    yield "interior", plane(.46).center(.8, .75).circle(.149).extrude(.003).val()
    for sign in (-1, 1):
        for i in (-1, 0, 1):
            pad = plane(0).center(i*.5, sign*1.225).rect(.25, .35).extrude(.025)
            if sign == -1 and i == -1:
                pad = pad.edges("|Z and <X and >Y").chamfer(.1)
            yield "termination", pad.val()
            yield "termination", plane(0).center(sign*1.225, i).rect(.35, .25).extrude(.025).val()
