"""onsemi Case 29-11, style 1. Straight lead bulk part before forming."""
PART = "electronic_transistor_to_92_bipolar_npn_45_volt_200_milliamp_onsemi_mpsa18g"
PACKAGE = "mpsa18g"
BOUNDS = [4.8, 3.7, 17.5]
PAGE = 2
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.39, .42, .46], .37),
    "legend": ("plastic", [.50, .49, .45], .50),
}


def solids():
    import cadquery as cq

    # A 4.80 mm diameter case with the legend face 1.30 mm in front of the leads.
    body = cq.Workplane("XY", origin=(0, 0, 12.7)).circle(2.4).extrude(4.8)
    trim = cq.Workplane("XY", origin=(0, -3.297, 15)).box(6, 4, 6)
    yield "coating", body.cut(trim).edges().fillet(.046).val()
    for x in (-1.27, 0, 1.27):
        lead = cq.Workplane("XY", origin=(x, 0, 6.35)).box(.47, .44, 12.7)
        yield "termination", lead.edges("|Z").chamfer(.06).val()
    for line, z in (("MPS", 16.06), ("A18", 15.09)):
        face = cq.Workplane("XZ", origin=(0, -1.297, z))
        word = face.text(line, .92, .003, font="Arial", combine=False)
        letters = word.val().Solids()
        if len(letters) != 3:
            raise ValueError("Check MPSA18 face lettering")
        for letter in letters:
            yield "legend", letter
