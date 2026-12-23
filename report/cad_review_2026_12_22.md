# KiCad review snapshot · 22 December 2026

The [live queue](../queue/terra_cad_review.csv) contained the same 678 distinct IDs as the December Make All review list. At this check, 666 had a decision and **170 had a complete CAD set**. Those totals answer different questions. The separate SK6805 EC15 build failure was outside this review.

| Outcome | Parts | Interpretation |
| --- | ---: | --- |
| Complete | 164 | Exact selections in the reviewed master registry |
| Pilot complete | 6 | Two fuses, two arrays and two plated holes |
| Blocked | 496 | Each had a matching entry in [blocked decisions](../kicad_agents/TERRA_CAD_BLOCKED_DECISIONS.md) |
| Open | 12 | Seven connectors, four switches and an RGB LED |

Among the 170 completed rows, 129 had a symbol and two footprint variants. The other 41 had the symbol and machine footprint. A separate hand-solder footprint can be unavailable. The check compared current outputs with the selected masters. Physical fit still depends on the underlying drawing review.

## Where a shared fix could help

The largest blocked families were ICs (255), connectors (78), mounting holes (34) and diodes (30). The most frequent IC package tokens were `soic_8` (74), `soic_16` (27), `dip_14` (16), `sot_23_5` (14), `tssop_48` (13) and `to_220` (11). Wide and exposed-pad variants count separately.

| Priority | Scope | First useful check |
| --- | --- | --- |
| Before publishing | 34 blocked parts still have assets | Inspect 22 with both footprints, three with only a machine footprint and nine with only a symbol. The package builder copies the assets in incomplete manifests. Review each retained asset for independent validity. |
| Smallest policy decision | 14 documented off-board items | Review an exact-ID exception for loose contacts, shunts, cable assemblies, free-hanging plugs, breadboards and jumpers. Test that board-mounted mates continue to require CAD. |
| Smallest technical experiment | Five TL431 and TLV431 variants | Test the installed grouped symbol through a real KiCad netlist and board update. Verify pads 2, 3, 6 and 7 share the anode net, 1 is cathode, 8 is reference and 4 and 5 remain NC for each ordering code. |
| Largest repeated package issue | 67 of 74 SOIC-8 rows mention silk | Start with TI D0008A. The 5.00 mm maximum body reaches the inner edge of the silk before mould flash. Prove lands and pinout, then evaluate a graphics-only revision with adequate clearance. Compare pads, paste, mask, pin 1 and courtyard before reuse. |
| Fabrication decision | 24 round holes and 10 slots | Set a reviewed fabrication rule for 18 plated and 16 unplated entries. Keep the exact finished dimensions, including 3.302 mm, and require explicit slot orientation. |
| Connector family | 17 long 4UCON blocks | Verify separate 3.5 mm and 5 mm drawings and end dimensions before deriving any shared geometry. |

These groups overlap. Among blocked rows, 222 mentions of silk and 53 of courtyard cover 254 distinct IDs. A mention can accompany unrelated electrical or identity problems. **No row was approved using a text search.**

## Evidence and repeatability

186 blocked and two completed rows cite a temporary path. Check the 12 MHz TAXM12M4RLBDDT2T crystal and BPW34FS photodiode first. Preserve traceable document revisions, page references and durable links before clearing caches.

Follow [Terra CAD review](../kicad_agents/TERRA_CAD_REVIEW.md) and rerun the live checks from the electronics root.

```powershell
python -X utf8 -m kicad_agents.cad_review --verify
python -X utf8 -m kicad_agents.cad_review --status blocked --topic retained --list
python -X utf8 -m kicad_agents.cad_review --status blocked --package soic_8 --topic silk --list
python -X utf8 -m kicad_agents.cad_review --status complete --topic temporary --list
```
