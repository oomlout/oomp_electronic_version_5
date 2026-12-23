# CAD retry evidence · 23 December 2026

[Retry instructions](../TERRA_CAD_RETRY.md) · [Live outcomes](../../queue/terra_cad_review.csv) · [Exact master selection](../../config/kicad_reviewed_masters.csv)

All dimensions are in mm. The first pass closed 13 of the 178 items. The DIP decision then closed four more and completed four earlier symbol-only approvals outside those 178. The DIP geometry below supersedes any older references to modified courtyards and holes, including the first LM239N build.

## Standard two-terminal parts

| Parts | Evidence and mapping | Limits |
|---|---|---|
| JCST B0530W and 1N4148W | Local manufacturer sheets, page 1 of each. SOD-123, cathode band. Use Device:D_Schottky and Device:D respectively. | Package identity and polarity are visible. No toleranced land recommendation on these pages. |
| JCST MMSZ5235B, MMSZ5238B, MMSZ5245B and MMSZ5248B | Local MMSZ5221B–5259B series sheet, page 1 outline and page 2 type table. Shared owner MMSZ5235B. Device:D_Zener. | Use the SOD-123 package only. Exclude SOD-123F and FL. |
| Legacy 1N4148W under onsemi | Generic catalogue SOD-123 switching diode with Device:D. | Supplier attribution remains unconfirmed. Do not transfer the JCST evidence or infer an order code. |
| M4 | Generic SMA rectifier, Device:D. | Verify the purchased termination type. |
| 0603 inductors, 30 Ω, 470 Ω and 33 nH | Device:L, two nonpolar ends, assumed standard 1608 metric chip terminations. | The ohm values are catalogue labels. Confirm the purchased component, impedance and operating frequency before use. |

For the JCST sheets, use `parts_source/<exact-id>/datasheet.pdf` at the individual or shared owner. On all diodes the banded cathode goes to 1, anode to 2. The machine SOD-123 pads are 0.90 × 1.20 at X ±1.65 with no separate hand option. SMA machine pads are 2.50 × 1.80 at ±2.00, hand 3.50 × 1.80 at ±2.50. The 0603 inductor has 0.875 × 0.95 pads at ±0.7875, hand 1.05 × 0.95 at ±0.875.

## 74LCX245MTCX

[onsemi datasheet](https://www.onsemi.com/pdf/datasheet/74lcx245-d.pdf), page 2 figure 1, page 7 ordering and page 9 case 948AQ. The [custom symbol](../../config/kicad_custom/electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_onsemi_74lcx245mtcx.yaml) gives both buses bidirectional ERC types. The stock HC245 candidate treated both buses as outputs. Pin 1 controls direction, 19 is active-low OE, 2–9 are A0–A7, 18–11 are B0–B7, 10 GND and 20 VCC.

Use the stock TSSOP-20 4.4 × 6.5, pitch 0.65. Maximum body 4.50 × 6.60 fits the 4.90 × 7.00 courtyard. Lead span 6.3–6.5, width 0.19–0.30 and length 0.45–0.75. Pads 1.475 × 0.40 at X ±2.8625 cover 2.125 to 3.60 from centre. End rows at Y ±2.925. No separate hand selection.

## DIP ICs use the installed stock KiCad geometry

Owner decision, 23 December. Use the same installed Package_DIP master for machine and hand with the correct row width and lead count. Stock 2.54 pitch, 7.62 row spacing and 0.80 drills for this batch. OOMP identification remains. Keep verified electrical corrections. The original drill and courtyard edits on 26 ICs are retired, including TI N14, TL494CN, onsemi DIP-6 and Infineon MS-001AB/AC. Socket connectors retain their separate connector drawings.

| Part | Electrical evidence | Assembly limits |
|---|---|---|
| LM239N | [TI SLCS006Z](https://www.ti.com/lit/ds/symlink/lm239.pdf) pp. 4, 27. Comparator:LM2901. Open collectors 1, 2, 13, 14. V+ 3, V− 12. Inverting and non-inverting pairs 4/5, 6/7, 8/9, 10/11. | [4040049/E](https://www.ti.com/lit/ml/mpdi002/mpdi002.pdf) maximum length 19.69 exceeds the stock 18.30 courtyard. Check formed leads and placement. |
| SN75176BP | [TI SLLS101I](https://www.ti.com/lit/ds/symlink/sn75176b.pdf) pp. 3, 20. R, active-low RE, DE, D, GND, A, B, VCC in order. A and B bidirectional. | P package, 8 leads. No separate toleranced TI P drawing relied on. |
| 6N139M | [Fairchild rev 1.0.2](https://www.onsemi.com/pdf/datasheet/6n139m-d.pdf) pp. 1, 10. Single channel, NC 1 and 4, A 2, K 3, GND 5, open collector VO 6, VB 7, VCC 8. Installed dual-channel candidate rejected. | DIP-8 maximum body 9.91 × 6.86. Check isolation distances. |
| ATF16V8B-15PU | [Atmel 0364K](https://ww1.microchip.com/downloads/en/DeviceDoc/Atmel-0364-PLD-ATF16V8B-8BQ-8BQL-Datasheet.pdf) pp. 2, 20, 23. Pin 1 I/CLK, 2–9 inputs, 10 GND, 11 I9/OE, 12–19 I/O, 20 VCC. | 20P3 maximum 26.924 exceeds the 25.90 stock courtyard. |
| SG3525ANG | [onsemi](https://www.onsemi.com/pdf/datasheet/sg3525a-d.pdf) pp. 1, 2, 8. Reference regulator output on 16, VC 13, VCC 15, outputs 11 and 14, ground 12. | N suffix PDIP-16 case 648. |
| SN75451BP, AT89C2051-24PU, VIPer12ADIP-E and VIPer22ADIP-E | Kept previously reviewed pin maps, including the two open-collector gates, MCU alternate functions and all repeated SOURCE and DRAIN connections. See each queue row's previous evidence. | Added stock DIP-8, DIP-20, DIP-8 and DIP-8 respectively. Check mains clearances and isolation for offline converters. |

The new 6N139M, SN75176BP and SG3525ANG pin lists live in [config/kicad_custom](../../config/kicad_custom). Mechanical selection does not certify a board layout. Check actual lead tolerances, spacing to adjacent components, insulation requirements and fabrication limits before manufacture.
