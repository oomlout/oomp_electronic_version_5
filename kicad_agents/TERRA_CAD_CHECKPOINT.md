# Current checkpoint: 22 December 2026, NTC thermistor audit

Live queue: **213 complete, 8 pilot_complete, 237 blocked, 220 open**. Two Ruilon NTC records are blocked pending verified lead forming and finished-hole fit; the 10D-9 legacy 1 A rating also conflicts with the manufacturer's 2 A specification. Details are in the queue and [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md). This update changed queue and documentation only; the focused suite previously passed 27 tests and 243 subtests. Continue all open reviews, preserve pending approvals and fallback restrictions, and leave shared packaging untouched.

---

# Current checkpoint: 22 December 2026, infrared receiver audit

Live queue: **213 complete, 8 pilot_complete, 235 blocked, 222 open**. Vishay TSOP4836 is blocked because the candidate symbol swaps supply and ground and the candidate footprint courtyard does not contain the nominal lens. The [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md) and queue record the exact evidence. This update changed queue and documentation only; the focused suite previously passed 27 tests and 243 subtests. Continue all open reviews and preserve pending approvals, fallback restrictions and shared packaging.

---

# Current checkpoint: 22 December 2026, fuse and holder audit

Live queue: **213 complete, 8 pilot_complete, 234 blocked, 223 open**. Six fuse and holder entries are newly blocked on documented manufacturer dimensional, identity, drill, clearance or single-clip representation questions. Details are in the queue and [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md), whose IDs match the blocked set. Only queue and documentation changed; the focused suite previously passed 27 tests and 243 subtests. Continue all open reviews, preserve pending approvals and fallback restrictions, and leave shared packaging untouched.

---

# Current checkpoint: 22 December 2026, crystal and resonator audit

Live queue: **213 complete, 8 pilot_complete, 228 blocked, 229 open**. Four crystal/resonator entries were investigated and blocked: two lack exact identity, the Murata CSTLS4M00G53-B0 needs verified maximum-body clearance, and the NDR 315 MHz part requires an exact order-specific drawing and land pattern. Evidence is in the queue and [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md), whose IDs match the blocked queue. These updates changed queue and documentation only; the focused suite previously passed 27 tests and 243 subtests. Continue reviewing all open components, preserve pending approvals and disabled fallback, and leave shared packaging untouched.

---

# Current checkpoint: 22 December 2026, 12 MHz crystal verified

Live queue: **213 complete, 8 pilot_complete, 224 blocked, 233 open**. TAXM12M4RLBDDT2T 12 MHz 3225 crystal was checked against its exact drawing: pins 1/3 are the resonator and 2/4 are grounded, and the manufacturer recommended lands match the official KiCad machine footprint. The official hand-solder footprint extends those lands outward. The component was regenerated, pins and pads compared, and library_current passed; regression coverage checks the pin assignments and lands. Five Atmel parts remain blocked on manufacturer maximum-body footprint clearance, with details in the [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md), which matches the live blocked IDs. The focused suite passed **27 tests and 243 subtests**, with one AnyIO deprecation warning. Continue all open reviews, preserve pending approvals and fallback restrictions, and leave shared packaging untouched.

---

# Current checkpoint: 22 December 2026, Atmel package audit

Live queue: **212 complete, 8 pilot_complete, 224 blocked, 234 open**. Five exact Atmel flash and microcontroller parts need footprints with adequate manufacturer maximum-body clearance: one SOIC-8 touches silkscreen, one PDIP-20 exceeds its courtyard, and three TQFP packages touch corner silkscreen before mold protrusion. Manufacturer drawing evidence is recorded in the queue and [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md), which matches the live blocked IDs. This update changed queue and documentation only; the focused suite previously passed 26 tests and 238 subtests. Continue all open reviews, preserve pending approvals and fallback restrictions, and leave shared packaging untouched.

---

# Current checkpoint: 22 December 2026, onsemi logic audit

Live queue: **212 complete, 8 pilot_complete, 219 blocked, 239 open**. Three additional onsemi logic parts are blocked: 74VHC123AMX has no maximum-body silkscreen end clearance; 74LCX245MTCX has bidirectional buses represented as tri-state outputs by its candidate official symbol; 74LVX3245MTCX needs a verified dual-supply 24-pin symbol. Datasheet evidence is recorded in the queue and [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md), which matches the live blocked IDs. This update changed queue and documentation only; the focused suite previously passed 26 tests and 238 subtests. Continue all open reviews, preserve pending approvals and fallback restrictions, and leave shared packaging untouched.

---

# Current checkpoint: 22 December 2026, TI 48-pin TSSOP audit

Live queue: **212 complete, 8 pilot_complete, 216 blocked, 242 open**. Seven TI 48-pin DGG parts were blocked after the manufacturer package outline showed no end clearance to the installed TSSOP-48 silkscreen, before allowing for mold flash. Their individual topology, symbol needs and datasheet pages are documented in the queue and [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md), whose IDs match the live blocked set. This update changed queue and documentation only; the focused suite previously passed 26 tests and 238 subtests. Continue all open reviews, preserve pending approvals and fallback restrictions, and leave shared packaging untouched.

---

# Current checkpoint: 22 December 2026, dual transistor audit

Live queue: **212 complete, 8 pilot_complete, 209 blocked, 249 open**. Two exact dual PNP transistor drawings identify a 2.20 mm maximum SOT-363 body length that overlaps the installed footprint silkscreen, and BCM857BS also has a different manufacturer-suggested land pattern. The generic dual N-channel MOSFET lacks part identity and terminal assignments. All are recorded in the queue and [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md), which matches all 209 blocked IDs. Focused suite last passed **26 tests and 238 subtests**; only queue and documentation changed. Continue the 249 open reviews, preserve fallback restrictions and pending approvals, and leave shared packaging untouched.

---

# Current checkpoint: 22 December 2026, long-header drawing audit

Live queue: **212 complete, 8 pilot_complete, 206 blocked, 252 open**. Seven additional long headers were blocked: four have catalogue pitch/body conflicts or manufacturer maximum body dimensions overlapping the installed footprint silkscreen; three lack an order-specific drawing covering the stated pin count or a suitable installed master. Each is documented in the queue and the [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md), which matches all 206 blocked IDs. Focused suite last passed **26 tests and 238 subtests**; this update changed queue and documentation only. Continue reviewing the 252 open rows, revisit blockers with exact evidence, preserve fallback restrictions and pending approvals, and leave shared packaging untouched.

---

# Current checkpoint: 22 December 2026, triple-row headers

Live queue: **212 complete, 8 pilot_complete, 199 blocked, 259 open**. Nine three-row header rows lack an exact purchased part and an installed official three-row master; their generic overall lengths conflict with the per-row lengths. Source research notes that the 63-pin comparable item has a different insulator construction and that the right-angle case needs its own drawing. The [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md) matches all 199 blocked IDs. Focused suite last passed **26 tests and 238 subtests**; this update changed queue and documentation only. Continue systematically, preserve fallback restrictions and pending approvals, and leave shared packaging untouched.

---

# Current checkpoint: 22 December 2026, package and identity review

Live queue: **212 complete, 8 pilot_complete, 190 blocked, 268 open**. Seven additional blockers document two TI CD4052B/CD4053B SOIC variants pending the exact D0016A mechanical drawing; one onsemi MMBT4403 with no orderable suffix; and four generic inductors lacking exact identity and terminal geometry. The [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md) matches all 190 blocked IDs. The focused suite previously passed **26 tests and 238 subtests**; these updates changed queue and documentation only. Continue all open reviews; preserve fallback restrictions, pending approval decisions and shared packaging.

---

# Current checkpoint: 22 December 2026, current-monitor identity audit

Live queue: **212 complete, 8 pilot_complete, 183 blocked, 275 open**. Three generic SOT-23 transistors lack identifiable part numbers and verified pin assignments. INA219 and INA228 catalogue pin metadata conflicts with TI package pinouts; the INA219 footprint selection also identifies the wrong package. All five are documented as blocked in the queue and the [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md). The previously reported focused suite passed **26 tests and 238 subtests**; these five blocker updates changed only queue and documentation. Continue open reviews and preserve all fallback restrictions.

---

# Current checkpoint: 22 December 2026, flash and socket review

Live queue: **212 complete, 8 pilot_complete, 178 blocked, 280 open**. This supersedes older counts and resume instructions. Winbond W25Q128JVSIQ was verified against its exact manufacturer order code, eight-pin SPI pinout and SOIC-8 208-mil package; it was regenerated and passed pin/pad comparison and library_current. Regression coverage checks its pinout and package.

Six BOOMELE IC socket rows are blocked because the linked DILB socket drawing identifies a different product series and exact compatibility has not been established. Micron MT29F1G01ABAFDWB is blocked because its U-PDFN drawing has eight pads and no exposed pad, whereas the similar installed official footprints include exposed pads. The [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md) lists all 178 blocked IDs. The focused suite passed **26 tests and 238 subtests**, with one AnyIO deprecation warning, after the Winbond selection; the last Micron blocker changed only the queue and guide.

Continue systematically through all 280 open reviews and revisit blockers with exact evidence. No pending approval was assumed; fallback restrictions remain and shared packaging was untouched.

---

# Current checkpoint: 22 December 2026, bus-switch ERC audit

Live queue: **211 complete, 8 pilot_complete, 171 blocked, 288 open**. This supersedes older counts and resume instructions. Research on TI SN74CBTD3384PWR found the installed pin-compatible 74xx:SN74CB3Q3384APW symbol assigns bidirectional FET switch terminals the tri_state output type. Its initially completed selection was withdrawn to prevent misleading ERC: source and working selections were reset to their original disabled-fallback state, the manifest is needs_review with zero assets, and generated evidence was archived under tmp/terra_cad/bus_switch_erc_audit. The queue retains the manufacturer pin and TSSOP package evidence. A regression prevents future selection of switch terminals represented only as outputs.

SN74LVC1G57DBVR is blocked because TI DBV0006A maximum body length extends into the installed SOT-23-6 silkscreen. The [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md) lists all 171 exact blocked IDs. No pending approval was assumed and shared packaging was untouched. The focused six-file suite passed **25 tests and 237 subtests**, with one AnyIO deprecation warning. Two related bus-switch variants, SN74CBTD3384DBR and SN74CBT3384APWRG4, are also blocked on the same symbol electrical-type problem; verify the APWRG4 suffix and DB package details. Continue with the 288 open components and revisit blockers using exact manufacturer evidence. Preserve fallback restrictions and do not broaden non-PCB exceptions or introduce unapproved project-specific masters.

---

# Current checkpoint: 21 December 2026, optocouplers and TSSOP logic

Live queue: **211 complete, 8 pilot_complete, 167 blocked, 292 open**. This supersedes earlier counts and resume instructions. Since the prior checkpoint, Sharp PC817X2NSZW, TI CD4052BPWR and TI SN74AVCH4T245PWR were verified, regenerated, compared against their symbol pins and footprint pads, and passed library_current. Their exact IDs and source evidence are in the queue. PC817 is through-hole; CD4052 and SN74AVCH use the official PW-16 TSSOP footprint and have no invented hand-solder variant. The SN74AVC symbol is a pin-compatible template; it does not imply the AVCH device lacks bus hold.

Eight further optocouplers were blocked: TLP124, TLP185, FOD817AS, SFH6106, LTV-817S, LTV-217, TLP701 and EL817(B)-F. The first seven need verified body/silkscreen or package clearance and isolation review; EL817 also needs an accessible exact-part manufacturer drawing. The [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md) lists all 167 exact blocked IDs. No pending decision was assumed approved. Shared packaging was untouched.

SN74HC266DR is additionally blocked because the installed pin-compatible symbol marks the open-drain outputs as ordinary outputs, which would misrepresent ERC. The focused six-file suite passed 24 tests and 237 subtests, with one AnyIO deprecation warning, after the SN74AVCH selection; the subsequent blocker changed only queue and guide. New regression coverage checks the CD4052 dual-multiplexer pinout. Continue systematically with the 292 open rows and revisit blockers when evidence becomes available. Preserve fallback restrictions and do not classify additional non-PCB accessories or create new project-specific masters without the required decision.

---

# Current checkpoint: 21 December 2026, optocoupler continuation

Live queue: **208 complete, 8 pilot_complete, 158 blocked, 304 open** (A 46, B 7, C 4, D 247). This supersedes all older counts and resume instructions. Four TI 16-pin logic ICs (CD4020BE, CD4060BE, CD4014BE, CD4511BE) and two optocouplers (6N137M and TLP250(F)) were verified, regenerated, compared to their selected pin and pad masters, and passed library_current. Both optocoupler records document the 6.02 mm copper spacing across footprint rows; final PCB isolation must be checked for the application. Their datasheets are in the temporary research cache, and the TLP250 link is to the Toshiba datasheet hosted by LCSC.

Since the preceding checkpoint, ten TI PDIP-14 logic parts were blocked on the known maximum-body/courtyard mismatch. Five onsemi six-pin optocouplers were blocked because their 8.89 mm maximum body exceeds the installed 8.12 mm DIP-6 courtyard. 6N139M is blocked because the installed similarly named symbol depicts a dual-channel circuit; its actual pinout is single-channel. TLP127(TPL,U,F) is blocked on maximum body versus silkscreen clearance and needs isolation review. TLP350(TP1,F) is blocked pending a matching single-output symbol and formed-lead footprint; unlike TLP250, its pin 7 is NC. The [blocker guide](TERRA_CAD_BLOCKED_DECISIONS.md) contains all 158 exact IDs. No pending approval was assumed. Shared packaging was not touched.

The focused six-file suite passed **23 tests and 234 subtests**, with one AnyIO pytest deprecation warning. The test was run after the TLP250 regeneration and before recording the last two blockers, which changed only the queue and blocker guide. Regression tests cover optocoupler pinouts and prevent reselecting the known undersized DIP footprints. Continue with the remaining open optocouplers and other families, verifying exact package options, symbol pin assignments, manufacturer dimensions and PCB isolation. Preserve fallback restrictions and do not classify additional non-PCB accessories without approval.

---

# Current checkpoint: 21 December 2026, later update

Latest courtyard audit: **202 complete, 8 pilot_complete, 140 blocked, 328 open** (A 46, B 7, C 4, D 271). Six TI 16-pin PDIP logic ICs (CD4051BE, CD4052BE, CD4053BE, CD4027BE, CD4028BE, CD4518BE) were rebuilt and validated. Nine prior completions were withdrawn after maximum manufacturer package length exceeded the footprint courtyard: LF347N, LM224N, LM348N, LM239N, IR2110PBF, IR2112PBF, IR2113PBF, IR2101PBF and IR2153PBF. Their selections were removed, generated manifests rebuilt as needs_review with no assets and fallback disabled, and previous evidence and generated files preserved under tmp/terra_cad/courtyard_audit_originals. The blocker guide includes all 140 IDs. The TI PDIP N mechanical drawing is cached as tmp/terra_cad/sheets/ti_mpdi002.pdf and linked in the queue. Focused suite: **22 passed, 228 subtests passed**, one AnyIO deprecation warning. Continue auditing package body envelope as well as hole and pad geometry.

Latest continuation: **205 complete, 8 pilot_complete, 131 blocked and 334 open** (A 46, B 7, C 4, D 277). Five additional through-hole Infineon drivers (IR2110PBF, IR2112PBF, IR2113PBF, IR2101PBF and IR2153PBF) were rebuilt, their pin/pad numbers compared and library_current passed. Three IR2110/IR2112/IR2113 wide-SOIC variants are newly blocked on manufacturer maximum body versus official footprint silkscreen clearance. The decision guide includes all 131 blocked IDs. No pending approvals were assumed. The focused six-file suite passed **21 tests and 231 subtests**, with one AnyIO pytest deprecation warning. Shared packaging was not touched.

The live queue now contains **200 complete, 8 pilot_complete, 128 blocked and 342 open**. Open groups: A 46, B 7, C 4, D 285. This update supersedes the earlier counts, open-diode instruction and sample prompt below. All diode rows now have a documented outcome. Continue systematically with the remaining IC and other families; revisit blockers when evidence becomes available. Exact completed IDs and supporting evidence are in the live queue and reviewed-master configuration.

Since the earlier checkpoint, 36 diodes, three shunt regulators, ten Infineon drivers and two RS-232/RS-485 interface ICs were completed. Two additional driver ICs require explicit pin symbols. The [blocked decisions guide](TERRA_CAD_BLOCKED_DECISIONS.md) groups all 128 blocked IDs; no decisions have been approved. Do not broaden non-PCB exceptions. Preserve shared packaging.

The TLV431BIDBVR official symbol deliberately leaves pad 2 substrate and pad 1 NC unconnected; TI permits the substrate to be left open or connected to anode. Its queue record documents this. The legacy BAW56 ID says common anode, but its documented device is a series diode and its generated symbol reflects the verified device. Five SOIC shunt regulators remain blocked because the installed KiCad symbol uses a grouped pin-number expression that the current generator cannot validate as four individual pads.

The focused suite listed below passed after this update: **20 passed, 224 subtests passed**, with one AnyIO pytest deprecation warning. Each completed record was regenerated and passed pin/pad comparison and library_current. Temporary cached LCSC manufacturer datasheets and batch logs remain under `tmp/terra_cad`; check the exact IDs before reuse.

Additional completions include ten verified logic ICs and eight power-management parts. The power-management selections distinguish fixed bypass from adjustable feedback on SPX5205 pin 4, and the SP6201 reset output from bypass-style outputs. The BL1117 SOT-223 and two Broadcom optocouplers are blocked on maximum body/silkscreen clearance; optocouplers also require verified insulation/creepage. Exact IDs and citations are in the live queue.

---

# KiCad handoff on 21 December 2026

The [live queue](../queue/terra_cad_review.csv) has 678 distinct IDs. The original eight pilots are unchanged. Of the 670 follow-ups, 131 were rebuilt and checked, 91 have documented blockers and 448 remain open. This checkpoint supersedes the starting counts in [the review guide](TERRA_CAD_REVIEW.md). Open groups are A 101, B 7, C 4 and D 336.

## Work saved

Filter the queue by `complete` for the exact changed component IDs and by `blocked` for individual engineering decisions in `result_evidence`. The 131 completions comprise 40 long headers, 31 amplifiers, 19 power ICs, 18 EEPROMs, six mounting holes, six resistor networks, five comparators, four timers and two resettable fuses.

[Reviewed selections](../config/kicad_reviewed_masters.csv) are keyed by exact legacy ID. [The loader](../working_oomp_populate_kicad_reviewed.py) runs from the extras generator and rejects conflicting selections. Preserve the disabled fallback and update the generator before rebuilding. The queue records evidence independently. Follow the guide for definition intake.

Each completed part passed source and working selection comparison, generation, comparison with installed symbol pins and footprint pads, OOMP footprint linkage and library_current. Pin-compatible templates are identified in the queue. Generic dimensions and package assumptions need checking before production substitution, particularly the catalogue-based SGM358 MSOP record. No shared library packaging was run.

The 91 blockers comprise 34 holes and slots, 17 terminal blocks, 14 off-board accessories outside current applicability rules, 11 TO-220 lead clearance decisions, nine heatsinks with PCB fixings, three definition rows, the SHOU HAN USB-C receptacle, CP2102-GMR and the C2118 package conflict. All three definition intake checks passed. No new applicability exception was added.

## Resume

Continue with open diodes. Check exact suffixes and cathode orientation. For R3000 the local drawing shows two axial packages. For BAT20J verify the catalogue manufacturer before using the ST reference. For MBR20200CTG reconcile the catalogue topology with the manufacturer's circuit. Review maximum lead and bend clearance before choosing axial pitches. Then process all other open families.

The same workspace has an optional untracked research cache in `tmp/terra_cad`. It includes a frozen starting queue, pre-change backups, PDFs in sheets and extracted pages in text. Files named j followed by a number map to the zero-based data row in start.csv, excluding the header. Confirm the ID and manufacturer before reusing any file. The JSON URL lists identify direct manufacturer sources. Use the live queue for progress. Temporary batch scripts target the original snapshot and should be reviewed before reuse.

The five focused test files listed in the guide plus [test_reviewed_masters.py](tests/test_reviewed_masters.py) passed with 18 tests and 139 subtests, no skips and one pytest deprecation warning from AnyIO.

## Prompt for another chat

```text
/goal Resume and finish the KiCad CAD review in C:\gh\oomp_electronic_version_5.

Read kicad_agents/TERRA_CAD_CHECKPOINT.md, kicad_agents/TERRA_CAD_REVIEW.md and queue/terra_cad_review.csv in full. Use the live CSV status by exact ID. At handoff 448 rows are open, 91 blocked, 131 complete and 8 pilot_complete.

Continue with the open diodes, then work through every remaining family. Revisit blockers where new evidence can resolve them. Preserve completed work, unrelated edits and all fallback restrictions.

Verify identity, pinout and dimensions against manufacturer drawings and official KiCad masters. Update the source generators, regenerate each resolved ID, compare emitted pins and pads, run library_current and record evidence in the CSV. Never guess geometry, invent hand-solder variants or broaden non-PCB exceptions. Document specific unresolved decisions and move on.

Save progress regularly. Add regression tests and run the focused suite. Continue autonomously until every row is verified complete, legitimately not applicable or has an actionable blocker. Leave shared packaging untouched. Report counts by category, changed IDs, non-PCB items, remaining decisions and test results.
```
