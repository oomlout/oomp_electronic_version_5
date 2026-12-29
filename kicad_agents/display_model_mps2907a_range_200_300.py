"""CJ MPS2907A. Straight leads before forming, legend on front face."""
PART = "electronic_transistor_to_92_bipolar_pnp_60_volt_600_milliamp_jiangsu_changjing_electronics_technology_co_ltd_mps2907a_range_200_300"
PACKAGE = "mps2907a_range_200_300"
BOUNDS = [4.5, 3.5, 18.8]
PAGE = 3
MATERIALS = {
    "coating": ("plastic", [.019, .018, .022], .46),
    "termination": ("metal", [.39, .42, .46], .37),
    "legend": ("plastic", [.50, .49, .45], .50),
}


def solids():
    import cadquery as cq

    # A 4.50 mm diameter case with the legend face 1.25 mm in front of the leads.
    body = cq.Workplane("XY", origin=(0, 0, 14.3)).circle(2.25).extrude(4.5)
    trim = cq.Workplane("XY", origin=(0, -3.247, 16.55)).box(6, 4, 6)
    yield "coating", body.cut(trim).edges("|Z").fillet(.025).val()
    for x in (-1.27, 0, 1.27):
        lead = cq.Workplane("XY", origin=(x, 0, 7.15)).box(.46, .43, 14.3)
        yield "termination", lead.edges("|Z").chamfer(.06).val()
    for line, z in (("MPS", 17.10), ("2907A", 16.11)):
        face = cq.Workplane("XZ", origin=(0, -1.247, z))
        word = face.text(line, .88, .003, font="Arial", combine=False)
        letters = word.val().Solids()
        if len(letters) != len(line):
            raise ValueError("Check MPS2907A face lettering")
        for letter in letters:
            yield "legend", letter
