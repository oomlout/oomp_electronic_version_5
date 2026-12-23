# TO-220 common-cathode Schottky rectifiers

The local manufacturer PDFs establish two separate orderable parts:

| Exact part | Manufacturer document | Electrical mapping | Remaining footprint work |
| --- | --- | --- | --- |
| onsemi MBR1545CTG | `parts_source/electronic_diode_schottky_dual_common_cathode_to_220_onsemi_mbr1545ctg/datasheet.pdf`, MBR1535CT/D rev. 8, pp. 1, 2 and 5, case 221A-09 | 1 anode, 2 cathode, 3 anode; metal tab 4 is cathode. 15 A total, 45 V. | Leads reach 0.88 × 0.64 mm; their 1.088 mm maximum diagonal almost fills the stock 1.1 mm finished drill before tolerances. Establish an appropriately sized finished hole, copper annulus, pitch tolerance and maximum assembly courtyard. |
| ST STPS20S100CT | `parts_source/electronic_diode_schottky_dual_common_cathode_to_220_stmicroelectronics_stps20s100ct/datasheet.pdf`, DS11281 rev. 2, pp. 1 and 7 | 1 anode, 2 cathode, 3 anode; metal tab is cathode. 20 A total, 100 V. | TO-220AB leads reach 0.88 × 0.70 mm; their 1.124 mm maximum diagonal exceeds the stock 1.1 mm drill. Establish an appropriately sized finished hole, copper annulus, pitch tolerance and maximum assembly courtyard. |

Both use the independently approved `Device:D_Schottky_Dual_CommonCathode_AKA` symbol for the three PCB leads. The tab is electrically live at cathode potential; heat-sink and mounting isolation must be considered in the application. No PCB footprint or symbol-to-footprint binding is approved by this electrical review. Project-history fallback remains disabled. The drawing and hole-fit checks apply separately to each exact part; the ratings are not interchangeable.

## Candidate larger finished holes

For a vertical three-hole footprint with nominal 2.54 mm pitch, and assuming a lead-centre deviation no greater than the drawing's pitch deviation from the centre lead, a conservative circular-hole test is `minimum finished radius >= half maximum lead diagonal + maximum centre deviation`. Onsemi's 2.42–2.66 mm pitch yields 0.12 mm deviation and a 0.664 mm required radius. ST's G1 2.40–2.70 mm yields 0.16 mm deviation and a 0.722 mm required radius. Thus an illustrative 1.80 mm nominal hole with a guaranteed 1.60 mm minimum finished diameter leaves at least 0.136 mm and 0.078 mm radial clearance respectively, before any unaccounted lead bend or non-coplanarity. This calculation does not establish a manufacturing specification, guarantee insertion, or approve a footprint.

The stock KiCad courtyard is based on a 10.00 × 4.40 mm nominal body, whereas the onsemi drawing allows 10.28 × 4.82 mm and ST allows 10.40 × 4.60 mm. An adaptation therefore also needs a documented maximum body-to-lead position, placement clearance, annular-ring and copper-spacing checks, and a finished-hole tolerance suitable for the selected fabricator. Tab and heatsink clearances remain application-specific. Do not infer a TO-220 footprint for another manufacturer from these calculations.

## Separate TO-247AC near-miss

Vishay `VS-MBR6045WT-N3`, document 94298 revision 30 August 2011 p. 1, identifies the exact 45 V, 2 × 30 A part and shows pin 1 and pin 3 anodes, pin 2 common cathode and the base connected to cathode. Its three-lead symbol can use the same independently approved master. The legacy ID and generated label say TO-247S, whereas the manufacturer specifies TO-247AC; resolve that naming discrepancy before a combined mechanical approval. The referenced TO-247AC mechanical drawing (Vishay document 79523) has not been established locally; the official footprint's 1.5 mm drill and maximum courtyard are not approved without it. Local source: `parts_source/electronic_diode_schottky_dual_common_cathode_to_247s_vishay_intertech_vs_mbr6045wt_n3/datasheet.pdf`.
