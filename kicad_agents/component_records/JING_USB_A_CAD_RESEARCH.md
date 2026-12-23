# Jing USB-A CAD research

The six blocked USB-A entries have separate cached manufacturer drawings in their
respective `parts_source/<id>/datasheet.pdf` files. Their PCB layouts are not
interchangeable. The installed KiCad `Connector_USB` candidates below are
leads for further verification, not approved selections.

| Part | Drawing evidence | Next check |
| --- | --- | --- |
| 912-121A2023S10100 | SMT contacts; recommended two 0.60 x 1.61 mm shell slots on 12.80 mm centres, four contacts spanning 7.00 mm; nominal body depth 10.6 mm. | Find an official footprint with these slot and land positions; verify pin-one orientation and board edge. |
| 902-131A1011D10100 | Four 0.9 mm contact holes; 2.1 mm shell holes on 14.00 mm centres, offset 2.71 mm from contact row. The front view identifies contacts 1–4, and the table names VBUS, D−, D+, GND. Body views show 14.10 x 14.40 mm. | Verify numbered orientation, shell holes and mating clearance against a suitable footprint. Standard 13.14 mm shell-hole spacing is not the drawing's 14.00 mm. |
| 901-211A1021D10100 | Four 0.9 mm contact holes; 2.3 mm shell holes on 13.140 mm centres, offset 2.71 mm from the contact row. Body views show 14.10 x 14.40 mm. | `USB_A_Connfly_DS1095` has matching nominal shell-hole centres and offset, but confirm contact orientation, hole and maximum-body clearance, and mating position. |
| 902-131A1021D10100 | Four 0.9 mm contact holes; 2.1 mm shell holes on 14.00 mm centres, offset 2.71 mm from contact row. Body views show 14.10 x 14.40 mm. | Check a 14.00 mm shell-hole footprint, pin mapping and mating clearance. |
| 903-232A1011D10100 | Body views show 13.60 x 14.40 mm and four contacts spanning 7.00 mm; the PCB layout in the cached drawing is incomplete. | Obtain the exact recommended hole and mounting layout and verify orientation before selecting a footprint. |
| 907-111A1012D10200 | Two stacked USB-A ports; eight 0.92 mm contact holes in two rows 2.60 mm apart, plus four shell holes, with two called out as 2.30 mm; contact numbering repeats 1–4 for each port on the drawing. | Verify the other shell-hole sizes, which row connects to each port, shell-pad positions, symbol mapping, maximum-body and mating clearances. KiCad's stacked 8-contact candidates need full cross-checks. |

The five through-hole source and working records now carry their respective
nominal plan-view dimensions and contact counts, replacing the inherited 912
metadata. `working_oomp_populate_connector_extra.py` supplies those values
for regeneration, and `working_oomp_populate_svg.py` limits the 912 and HRO
USB defaults to their exact part identities. Existing rendered SVGs may still
show the previous generic connector: they have not been verified or refreshed.
The generic 12-pin USB-C and Shou Han HRO-derived connector metadata was
subsequently corrected as described in the checkpoint. The USB-A rows have
part-specific blockers and regeneration guards; no CAD master is selected.
