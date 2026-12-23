# Infineon IR2101PbF PDIP CAD review

The manufacturer's [IR2101(S)/IR2102(S) datasheet](https://www.infineon.com/dgdl/ir2101.pdf?fileId=5546d462533600a4015355c7a755166c) identifies the lead-free IR2101PbF eight-lead PDIP ordering option on page 14. Page 5 gives the IR2101 pin functions: 1 VCC, 2 HIN, 3 LIN, 4 COM, 5 LO, 6 VS, 7 HO, 8 VB. IR2102 has inverted inputs and is not substituted. The official `Driver_FET:IR2101` master matches these functions.

Page 13 MS-001AB drawing gives 2.54 mm pitch, 7.62 mm constrained lead row spacing, maximum body 10.92 by 7.11 mm, up to 0.25 mm mold protrusion, 0.558 by 0.381 mm maximum lead cross-section, and 0.25 mm positional tolerance at maximum material condition. The guarded official DIP-8 footprint adaptation retains pad centers and 1.6 mm diameter copper, increases finished holes from 0.8 to 1.0 mm, and encloses maximum body and protrusions plus 0.25 mm clearance in the courtyard. A conservative fit bound is sqrt(0.558² + 0.381²) + 0.25 = 0.926 mm, smaller than the specified finished hole. Fabrication must meet the finished-hole requirement; high-voltage clearances, bootstrap layout and board-specific constraints remain the designer's responsibility. The same through-hole footprint is usable for both assembly variants. Default official silkscreen is owner-approved.

The part uses exact reviewed master selections, disabled project fallback and a guarded reusable geometry transform, so changes survive targeted regeneration. Local drawing copy: `tmp/terra_cad/sheets/j51.pdf`.

## IR2153PbF

The separate [IR2153(D)(S) datasheet](https://www.infineon.com/dgdl/ir2153.pdf?fileId=5546d462533600a4015355c8c5fc16af), page 9, identifies IR2153PbF as the non-D lead-free PDIP option; page 5 gives 1 VCC, 2 RT, 3 CT, 4 COM, 5 LO, 6 VS, 7 HO and 8 VB, matching `Driver_FET:IR2153`. Page 7 shows the same MS-001AB drawing and tolerances, permitting the same independently guarded footprint adaptation and fit calculation above. Local copy: `tmp/terra_cad/sheets/j374.pdf`. IR2153D is a different ordering option and is not substituted.
