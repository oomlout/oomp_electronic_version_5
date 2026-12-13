# Display render backfill, 9 December 2026

## Completed R-6 rectifiers

- `electronic_diode_rectifier_r_6_mdd_microdiode_semiconductor_6a10`
- `electronic_diode_rectifier_r_6_mdd_microdiode_semiconductor_10a10`

Both studio views, full mat images and mat thumbnails were inspected. Each page
was published individually and passed the runbook mat delivery assertions. The
MDD drawings identify the respective markings; the KiCad R-6 model has a 9.12 mm
body diameter, 0.02 mm above the stated maximum, and shortened bent leads. The
render recipes disclose those differences and their illustrative typography.

## Delivered SURMETIC 40 Zeners

- `electronic_diode_zener_do_27_onsemi_1n5338brlg`
- `electronic_diode_zener_do_27_onsemi_1n5339brlg`
- `electronic_diode_zener_do_27_onsemi_1n5350brlg`

The onsemi 1N53 family datasheet identifies the case dimensions, cathode band and
individual device markings. The installed KiCad DO-27 model does not match the
body size. The drawing-based generator depicts a body 8.65 by 3.50 mm and leads
1 mm in diameter, shown trimmed to 6 mm for a readable display; the datasheet
specifies leads at least 25.4 mm long. Band width, typography and end transitions
are illustrative. All three studio views, full mat images, and mat thumbnails
were inspected; each exact page was published and passed the runbook delivery
assertions. The publisher reported a pre-existing missing per-ID datasheet copy
source for 1N5350B; model evidence uses the 1N5338B series-anchor datasheet.

## Delivered ST DB4 DIAC

`electronic_diode_diac_do_35_stmicroelectronics_db4` has a drawing-based
DO-35 model and a blue-body `DB4` preview, based on the manufacturer data sheet
pages 3–4. The body is 3.8 by 1.75 mm; 0.5 mm leads are illustrated trimmed
to 6 mm, compared with at least 28 mm as supplied. Blue shade, typography and
shape are illustrative. It is bidirectional and has no cathode band. Its
studio view, full mat image and thumbnail were inspected. Its exact page was published and passed the runbook delivery assertions.

The batch-scoped `git diff --check` passed. The repository-wide check reported
trailing whitespace in unrelated resistor configuration changes; those files
were not edited for this batch. The runbook's targeted test suite passed:
40 passed, with one external pytest deprecation warning.

## Delivered MDD 1A7G rectifier

`electronic_diode_rectifier_r_1_mdd_microdiode_semiconductor_1a7g` uses a
drawing-based R-1 model from the MDD 1A1G–1A7G series datasheet page 1. The
body is 3.20 by 2.45 mm and the leads are 0.60 mm diameter, shown trimmed to
6 mm rather than the specified minimum 25.4 mm. Its band, typography and end
transitions are illustrative. The studio image, full mat image and thumbnail were reviewed; the exact page
was published and passed the runbook delivery assertions.

## Held: MBR20200CTG classification

`electronic_diode_schottky_dual_independent_to_220_onsemi_mbr20200ctg` is classified as dual independent in its catalogue ID, but
onsemi [MBR20200CT/D Rev. 11](https://www.onsemi.com/pdf/datasheet/mbr20200ct-d.pdf)
page 1 shows shared cathode terminals 2 and 4 and an AKA marking. Resolve the
catalogue identity/classification before treating this as an exact match.

## Delivered onsemi MBR1545CTG

`electronic_diode_schottky_dual_common_cathode_to_220_onsemi_mbr1545ctg` uses the KiCad TO-220-3 STEP; body, hole, pitch and
lower leads were compared with onsemi case 221A-09 (datasheet pages 1 and 5).
The device code and AKA polarity follow the manufacturer marking diagram;
typography, position, shoulder shape and omission of variable date/assembly codes
are illustrative. Studio, full mat and thumbnail were visually inspected. Its
exact catalogue page passed the mat delivery check.

## ESDA6V1-5SC6 footprint conflict

`electronic_diode_tvs_array_sot_23_6_stmicroelectronics_esda6v1_5sc6` is a six-lead SOT23-6L with marking `EC62` per ST
datasheet pages 1 and 4, but its local KiCad manifest selects the three-pad
`Package_TO_SOT_SMD:SOT-23` footprint for both variants. The six-lead render can proceed from the manufacturer drawing; the existing
footprint needs separate correction outside this render-only process.

## Held: KBL608 manufacturer evidence

`electronic_diode_bridge_rectifier_kbl_mdd_microdiode_semiconductor_kbl608` links to the local KBL406 datasheet, which covers
KBL4005–KBL410 4 A devices and does not identify KBL608. The exact KBL608
[listing-linked PDF](https://jlc-prod-smt.oss-eu-central-1.aliyuncs.com/smtDataManualFile/8588895514402570240-C3079.pdf)
returned HTTP 403. An exact manufacturer outline and marking are needed to
validate the proposed KBL model.

## Delivered Littelfuse SP0503BAHTG

`electronic_diode_tvs_array_sot_143_littelfuse_sp0503bahtg` uses the KiCad SOT-143 model; its body, height, lead span and wide pin-1 terminal match the manufacturer datasheet page 3. The `503B` marking is oriented relative to pin 1; typography and pin dot are illustrative. The studio image, full mat image and thumbnail were inspected; the exact page passed the delivery check.

## Delivered ST ESDA6V1-5SC6

`electronic_diode_tvs_array_sot_23_6_stmicroelectronics_esda6v1_5sc6` uses the KiCad SOT-23-6 STEP, adjusted in height to match ST datasheet pages 1 and 4. The `EC62` marking is manufacturer specified; lettering and pin dot are illustrative. The studio, mat image and thumbnail were inspected, and the catalogue page passed the delivery check. The separate three-pad footprint conflict remains as noted above.

## Next-batch research

Diodes Incorporated [DT1042-04SO datasheet](https://www.diodes.com/assets/Datasheets/DT1042-04SO.pdf) pages 1 and 4 document SOT26, `BC1` product code and pin-1 dot. The local file attached to the onsemi 1N4148WS catalogue entry is a Jiangsu Changjiang datasheet; it is not manufacturer evidence for onsemi 1N4148WT. The attempted onsemi PDF URL returned HTML, not a PDF.

## Delivered BrightKing and Hongjiacheng bidirectional SMB TVS diodes

`electronic_diode_tvs_smb_brightking_p6smb6_8ca_tr13` and `electronic_diode_tvs_smb_hongjiacheng_smbj6_5ca`: their manufacturer drawings support the `6V8C` and `AK` codes and unbanded bidirectional bodies. The adjusted KiCad SMB model is 5.30 × 3.55 × 2.15 mm with 4.47 mm body length; terminal reshaping and typography are illustrative. See [package evidence](DISPLAY_RENDER_BIDIRECTIONAL_SMB_RESEARCH.md). Full studio, studio thumbnail, full mat and mat thumbnail were inspected, including scale against the millimetre grid. Each exact catalogue page was published and passed the mat delivery and studio artifact checks.

Batch validation: `python -m pytest kicad_agents/tests/test_package_markings.py kicad_agents/tests/test_display_render_metadata.py kicad_agents/tests/test_populate_workflow.py -q` passed 40 tests (one dependency deprecation warning). Repository-wide `git diff --check` reports whitespace in unrelated existing config, tests, and generated STEP changes; these were not modified as part of this batch.

- Delivered `electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so`: manufacturer BC1 and pin-one dot reviewed; full studio, mat and both thumbnails inspected. Exact-ID publication and documented mat delivery check passed. Evidence: `DISPLAY_RENDER_DT1042_04SO_RESEARCH.md`.

- Delivered `electronic_diode_schottky_dual_common_cathode_to_220_stmicroelectronics_stps20s100ct`: full studio, mat and both thumbnails inspected; ST code and corrected TO-220 dimensions reviewed. Exact-ID publication and documented mat delivery check passed. Evidence: `DISPLAY_RENDER_STPS20S100CT_RESEARCH.md`.

- In progress `electronic_led_0603_red_clear`: selected LCSC C2286 supplied by user as representative. 7,376,600 displayed in first-page 0603 red search; catalogue-wide stock ranking remains unverified. Manufacturer PDF matches the already-reviewed KENTO model; generic source record links the LCSC example. Studio session 36784 running, not delivered; mat and delivery checks outstanding. Other sizes and drawing links: `DISPLAY_RENDER_GENERIC_LED_LCSC_RESEARCH.md`.

- Batch validation: `python -m pytest kicad_agents/tests/test_package_markings.py kicad_agents/tests/test_display_render_metadata.py kicad_agents/tests/test_populate_workflow.py -q`: 40 passed, 1 pytest deprecation warning.

- Delivered `electronic_led_0603_red_clear`: C2286 verified first in descending-stock LCSC 0603 red search; reviewed studio/mat and thumbnails, correct 1.6 x 0.8 mm grid scale and green cathode corner. Exact page published; documented mat delivery check and C2286 README link passed. Supersedes the earlier in-progress note.

- In progress `electronic_led_0402_red_clear`: stock-leading XINGLIGHT XL-1005SURC C25503345, red/water-clear, dimensions and cathode evidence recorded in `DISPLAY_RENDER_GENERIC_0402_RED_CLEAR_RESEARCH.md`; source LCSC link and drawing-based model prepared. Studio render running in command session 66848 (started 2026-12-09 21:17 UK); await completion, inspect studio and thumbnail, generate and review mat, publish and run delivery check before recording delivered. No mat or page published yet.

- In progress: `electronic_led_0402_red_clear` studio session 74681 (first image archived in `tmp/display_render/terra_backfill/0402_first_review` because the cathode line was obscured); `electronic_led_0805_red_clear` studio session 41024. Corrected models use the individual LCSC drawing markings and face the cathodes toward the camera. Poll existing sessions; visually inspect, then render and inspect mats before publication. `electronic_led_0201_red_clear` and `electronic_led_1206_red_clear` have new model generators, staged recipes, evidence notes and representative links but have not yet been rendered. All four remain undelivered until the standard checks pass.

- In progress batch of five generic LEDs: 0402 revised studio image and thumbnail inspected, mat rendering session 51760; 0805 studio image and thumbnail inspected, mat rendering session 26076. The 1206 studio render is running in session 47222 and 0201 in session 94656. 5 mm red clear C779438: red/clear evidence and measured drawing-based radial model prepared and recipe staged; no render yet. The radial recipe uses `radial_5mm_tuozhan` so mat framing lays it on its side. Poll these exact sessions and finish visual, mat, publication and delivery checks before recording delivery.

- Delivered `electronic_led_0402_red_clear`: LCSC C25503345 highest-stock 0402 red result; drawing confirms clear lens and green cathode line. The corrected studio, thumbnail, mat and mat thumbnail were inspected, with 1.0 x 0.5 mm scale confirmed against the grid. Exact page published; runbook mat delivery check and example link passed. Supersedes the earlier in-progress notes.

- Delivered `electronic_led_0805_red_clear`: C965812 leads stock-sorted 0805 red search; clear lens and paired cathode corners reviewed against drawing. Studio and mat plus both thumbnails inspected; 2.0 x 1.25 mm scale confirmed against grid. Exact page published; runbook mat delivery check and LCSC link passed.

- In progress: `electronic_led_1206_red_clear` studio session 47222; `electronic_led_0201_red_clear` studio session 94656; `electronic_led_5_mm_red_clear` studio session 95011. Poll existing sessions, inspect close-ups and thumbnails, generate and inspect mats, recheck intake, publish and run delivery checks. 0402 and 0805 were delivered above.

- The 1206, 0201 and 5 mm studio renders finished and their full images and thumbnails were inspected. Their measuring-mat renders are running in sessions 90999, 12205 and 75712 respectively. Inspect both mat images, recheck intake and complete publication and delivery checks before marking these IDs delivered.

- Delivered `electronic_led_1206_red_clear`: C2827254 is the stock-leading red 1206 example. Clear lens and cathode bar were checked against the drawing; the mark is visible in the linked close-up and on the far side in the mat view. Both images and thumbnails were inspected, scale checked, exact page published and mat delivery check passed.

- Delivered `electronic_led_0201_red_clear`: C55613443 is the stock-leading red 0201 example. The unmarked clear body, full studio and mat images and both thumbnails were reviewed, including its approximately 0.57 mm length on the grid. Exact page and mat delivery check passed.

- Delivered `electronic_led_5_mm_red_clear`: C779438 is the stock-leading red 5 mm example. Clear lens, flange flat and unequal leads were checked against its drawing. The full studio, side-laid mat and both thumbnails were inspected; exact page and mat delivery check passed.

- Next batch: `electronic_led_10_mm_blue_clear` uses tied highest-stock 10 mm example C55613442. Its drawing-based model passed actual mesh bounds checking; studio session 14125 is running. Inspect full studio and thumbnail, generate and inspect a side-laid mat and thumbnail, recheck intake, then publish and run the documented delivery check. `electronic_led_3_mm_red_tint` already has a render and is skipped under the user's existing-render instruction.

- Delivered `electronic_led_10_mm_blue_clear`: C55613442's drawing establishes the clear unpowered body, round flange and unequal leads. Full studio and mat plus thumbnails were inspected; the side-laid 40.4 mm overall length and 10 mm body agree with the grid. Exact page and mat delivery check passed.

- In progress: `electronic_led_10_mm_yellow_clear`, C55613439, whose independent drawing confirms the same exterior and clear unpowered lens. Studio session 92688 is running; inspect both studio images, create and inspect both side-laid mat images, recheck intake, publish and run delivery check. The three other tied-stock 10 mm examples were retrieved into temporary research storage: C55613440 is yellow-green, C55613439 yellow, and C55613438 orange; avoid treating yellow-green as an exact green match.

- In progress: `electronic_led_0603_green_clear` uses C7496818, the stock-leading green example. Its clear lens, 1.6 x 0.8 x 0.6 mm body and two green cathode patches were checked against the manufacturer's photograph and drawing. Geometry bounds were checked; studio session 38834 is running. Inspect full studio, thumbnail, mat and mat thumbnail, recheck intake and run delivery check before marking delivered.

- Delivered `electronic_led_10_mm_yellow_clear`: C55613439 is a stock-tied leading 10 mm yellow example; the clear unpowered lens and measured body match the manufacturer drawing. Studio, sideways mat image and both thumbnails inspected; scale, exact page publication and mat delivery check passed.

- In progress `electronic_led_0603_green_clear`: C7496818 stock-leading example. Drawing, full studio and thumbnail reviewed, including paired green cathode marks. Mat session 69207 running; inspect mat and thumbnail, recheck intake, publish and run delivery check before marking delivered.

- Delivered `electronic_led_0603_green_clear`: C7496818 is the stock-leading example; manufacturer drawing, clear lens and paired cathode marks reviewed. Studio, mat and both thumbnails inspected, scale checked, exact page published and delivery check passed.

- In progress `electronic_led_0603_yellow_clear`: C965802 highest matching yellow-clear result in saved stock search; drawing, underside triangle and cathode markings reviewed. Recipe staged; studio session 7102 running. Inspect studio, render and inspect mat, check intake, publish and run delivery check.

- Delivered `electronic_led_0603_yellow_clear`: C965802 highest matching yellow-clear result in stock-sorted search. Drawing, studio, mat and both thumbnails inspected; page published and mat delivery check passed.

- In progress `electronic_led_3_mm_red_clear`: stock-leading matching C2895462, clear resin, 3 mm lens, 3.8 mm flange and full unequal leads checked. Drawing-based geometry bounds verified and recipe staged. Studio session 30194 running; inspect, render and inspect mat, recheck intake, publish and run delivery check.

- In progress `electronic_led_3_mm_red_clear`: studio and thumbnail inspected, mat session 12844 running. `electronic_led_0805_green_clear`: C2297 stock-leading green 0805; same exact KENTO model and drawing reviewed, studio session 71846 running. Inspect both outputs and thumbnails, recheck intake, publish and run delivery checks.

- Delivered `electronic_led_3_mm_red_clear`: representative XINGLIGHT XL-302SURC (C2895462); reviewed studio, mat and thumbnail; delivery checks passed.

- Delivered `electronic_led_0805_green_clear`: representative KENTO KT-0805G (C2297); reviewed studio, mat and thumbnail; delivery checks passed.

- Delivered `electronic_led_0402_green_clear`: representative XINGLIGHT XL-1005UGC (C965793); reviewed studio, mat and thumbnail; delivery checks passed.

- Delivered `electronic_led_0201_green_clear`: representative MEIHUA MHT126UGCT (C55613447); reviewed studio, mat and thumbnail; delivery checks passed.

- Delivered `electronic_led_1206_green_clear`: representative XINGLIGHT XL-3216UGC-FB (C3646937); reviewed studio, mat and thumbnail; delivery checks passed.

- `electronic_led_0201_blue_clear`: delivered; MEIHUA MHT126UBCT [C55613448](https://www.lcsc.com/product-detail/C55613448.html); clear unpowered lens, no top mark, underside chamfered anode. Studio and mat images and thumbnails visually reviewed; local delivery check passed.

- `electronic_led_1206_blue_clear`: delivered; XINGLIGHT XL-3216UBC [C965827](https://www.lcsc.com/product-detail/C965827.html); clear unpowered lens, green cathode corner marks. Studio and mat images and thumbnails visually reviewed; local delivery check passed.

- `electronic_led_0603_blue_clear`: delivered; TUOZHAN P2-0603B1TS2-06T-001 [C7496819](https://www.lcsc.com/product-detail/C7496819.html); clear unpowered lens, green cathode patches. Studio and mat images and thumbnails visually reviewed; local delivery check passed.

- `electronic_led_0805_blue_clear`: delivered; XINGLIGHT XL-2012UBC [C965817](https://www.lcsc.com/product-detail/C965817.html); clear unpowered lens, green cathode marks. Studio and mat images and thumbnails visually reviewed; local delivery check passed.

- Delivered `electronic_led_0402_yellow_clear` (LCSC C25503856) and `electronic_led_0805_yellow_clear` (LCSC C2296): reviewed studio and scaled mat plus thumbnails; exact pages and delivery checks passed.

- Delivered `electronic_led_0201_yellow_clear` (LCSC C5440628): studio and scaled mat plus thumbnails inspected; exact page and delivery check passed.

- Delivered `electronic_led_1206_yellow_clear` (LCSC C51933319): corrected and reviewed cathode marking, studio and scaled mat plus thumbnails; exact page and delivery check passed.

- Delivered `electronic_led_0805_yellow_clear_hubei_kento_elec_kt_0805_y`: C2296 KT-0805Y drawing and rounding tolerance checked; studio and mat images and thumbnails reviewed; publication and delivery checks passed.

- Reopened `electronic_led_3_mm_red_clear`: sibling model review found an internal support protruding through the lens; repair and review replacement before counting it delivered. Existing published files retained until replacement is ready.

- In progress: `electronic_led_3_mm_red` rerendering after narrowing supports within lens (session 56980); `electronic_led_5_mm_red` studio reviewed and mat rendering (session 4329); `electronic_led_3_mm_red_clear` corrective studio rendering separately (session 26749), existing page retained. Generic 10 mm blue/yellow recipes staged. IDs remain held pending required reviews.

- Delivered `electronic_led_5_mm_red`: LCSC C779438 representative drawing checked, studio and mat full images and thumbnails reviewed, page delivery checks passed.

- Delivered `electronic_led_3_mm_red`: LCSC C779429 drawing checked; corrected studio, sideways mat and thumbnails reviewed, scale and page delivery checks passed.

- Corrected and redelivered `electronic_led_3_mm_red_clear`: narrowed internal supports, inspected studio and mat with thumbnails, and passed publication checks.

- Reopened for LCSC evidence and physical-dimension review: `electronic_led_10_mm_blue_tint`, `electronic_led_10_mm_green_tint`, `electronic_led_10_mm_red_tint`, `electronic_led_10_mm_yellow_tint`, `electronic_led_3_mm_blue_tint`, `electronic_led_3_mm_green_tint`, `electronic_led_3_mm_yellow_tint`, `electronic_led_5_mm_blue_tint`, `electronic_led_5_mm_red_tint`, `electronic_led_5_mm_yellow_tint`. Earlier backfill used illustrative generic models before the stock-ranked example instruction; pages remain available while these are held.

- Delivered `electronic_led_10_mm_blue`: LCSC C55613442, clear unpowered lens, drawing, studio, sideways mat and thumbnails reviewed, scale and publication checks passed.

- Delivered `electronic_led_10_mm_yellow`: LCSC C55613439, clear unpowered lens, drawing, studio, sideways mat and thumbnails reviewed, scale and publication checks passed.

- In progress `electronic_led_5_mm_red_tint`: first matching saved stock-ranked example XINGLIGHT C2895492; page 1 and page 7 checked, corrected drawing-based render running in session 22655 under `tmp/display_render/terra_backfill/5mm_red_tint_corrected`. Inspect studio and thumbnail, install with backup, regenerate and inspect mat, then republish and check.

- Corrected and redelivered `electronic_led_5_mm_red_tint`: stock-ranked C2895492, its drawing, studio, sideways mat and thumbnails inspected; page and delivery checks passed.

- Delivered `electronic_led_0603_yellow_clear_hubei_kento_elec_kt_0603_y`: C2287 linked family drawing checked, studio and mat images and thumbnails reviewed; local delivery checks passed.

- Delivered `electronic_led_0805_red_clear_hubei_kento_elec_kt_0805_r`: C2295 linked family drawing checked; studio and mat images and thumbnails reviewed; local delivery checks passed.

- Delivered `electronic_led_1206_yellow_clear_hubei_kento_elec_kt_1206_y`: C2298 linked family drawing checked; corrected triangular cathode mark, studio and mat images and thumbnails reviewed; local delivery checks passed.

- Delivered `electronic_led_0402_blue` and `electronic_led_0402_blue_clear`: Yongyu SZYY0402B, LCSC C434447; full studio and mat images and thumbnails reviewed; local README, current mat, linked close-up and website primary verified. Evidence: `DISPLAY_RENDER_YONGYU_SZYY0402B_RESEARCH.md`.

- Delivered `electronic_led_4020_side_view_rgb_sk6812_opsco_optoelectronics_sk6812side_a`: OPSCO SK6812SIDE-A-012 family example C5378721; simplified drawing-based lens and contacts; studio and mat images and thumbnails reviewed; mat and local page delivery checks passed.

- Delivered `electronic_led_0805_blue_clear_hubei_kento_elec_kt_0805_b` from C2293 linked KENTO specification; 0.85 mm drawing within stated catalogue tolerance, reviewed studio and mat plus thumbnails, verified local delivery.

- Delivered `electronic_led_0805_yellow_green_clear_hubei_kento_elec_kt_0805_yg` from C2292 linked KENTO specification; 0.85 mm drawing within stated catalogue tolerance, reviewed studio and mat plus thumbnails, verified local delivery.

- LED reconciliation 2026-12-10: 43 delivered, 31 pre-existing renders skipped under the user instruction, 97 explicitly held in the exact-ID ledger. Active intake process check found none. Generic holds require a matching stock-ranked LCSC example and lens/marking evidence; a fresh stock-sort request for `3mm green led` to the documented LCSC API returned HTTP 200 with application code 405 `Product search error`. Other holds record specific dimensional, footprint, suffix or manufacturer evidence discrepancies. Continue to revisit these holds as evidence becomes available while progressing to the diode backlog.

### Diode bridge batch: drawing and footprint holds

- `electronic_diode_bridge_rectifier_mbs_mdd_microdiode_semiconductor_mb10s_50mil` — held: MDD MB1S–MB10S Rev 2024A2 p1 drawing: body 4.5–4.9 x 3.6–4.0 x 2.3–2.7 mm; catalogue width 2.6 mm is outside drawing. Resolve catalogue dimensions and MBLS footprint compatibility before rendering.
- Follow-up on MB10S-50MIL and MB6S-50MIL: the shared MDD family drawing specifies a 2.2–2.6 mm lead pitch, while the MB10S source calls the package “50 mil pitch” without supporting evidence. The supplier listings identify the exact suffix but do not specify pitch; the meaning of the suffix and applicability of the generic family drawing remain unverified. Do not infer a 1.27 mm pitch from the suffix or publish either model until the exact package is resolved.
- `electronic_diode_bridge_rectifier_mbf_mdd_microdiode_semiconductor_mb10f_50mil` — held: MDD MB05F–MB10F Rev 2026A1 p1 shows MBF body 4.5–4.95 x 2.3–2.7 x 1.2–1.6 mm, inconsistent with catalogue 4.6 x 3.5 x 2.2 mm and selected MBLS footprint. Resolve package/footprint and dimensions.
- `electronic_diode_bridge_rectifier_db_mdd_microdiode_semiconductor_db107` — held: Exact MDD DB101–DB107 Rev 2024A2 p1 available; catalogue lacks a machine footprint and dimensions 10 x 5 mm do not resolve clearly to its 6.2–6.5 mm body drawing. Verify physical envelope, orientation and suitable footprint.
- `electronic_diode_bridge_rectifier_dbs_mdd_microdiode_semiconductor_db107s` — held: Exact MDD DB101S–DB107S Rev 2024A4 p1 available; catalogue lacks a machine footprint; reconcile body 6.2–6.5 mm vs catalogue 10 x 5 mm (10 mm includes terminal span), orientation and suitable footprint.
- `electronic_diode_bridge_rectifier_kbu_mdd_microdiode_semiconductor_kbu808` — held: MDD KBU808 drawing and KiCad KBU model reviewed in DISPLAY_RENDER_MDD_BRIDGE_FAMILY_REVIEW.md; catalogue 28.6 mm length differs from drawn 22.7–23.7 mm body; viewing direction and +/~ /~ /− pin mapping must be resolved.

### Bridge and SOD323 evidence batch

- `electronic_diode_bridge_rectifier_br_6_mdd_microdiode_semiconductor_kbpc608` — held: Exact MDD KBPC6005–KBPC610 p1 shows 14.7–15.7 mm square BR-6 body and round 1.0–1.1 mm leads; catalogue 28.6 mm square and GeneSiC KBPC_T flat-tab footprint/model represent a different package.
- `electronic_diode_bridge_rectifier_br_6_mdd_microdiode_semiconductor_kbpc610` — held: MDD family KBPC6005–KBPC610 p1 covers KBPC610 and specifies 14.7–15.7 mm square BR-6 and round leads; catalogue 28.6 mm square and GeneSiC KBPC_T flat-tab footprint/model represent a different package; independent C3085 document retrieval returned 403.
- `electronic_diode_bridge_rectifier_kbpc_8_mdd_microdiode_semiconductor_kbpc1010` — held: Exact MDD KBPC10005–KBPC1010 p1 shows 18.5–19.6 mm square BR-8 with round leads; catalogue 28.6 mm square and GeneSiC KBPC_T flat-tab footprint/model represent a different package.
- `electronic_diode_bridge_rectifier_kbpc_25_mdd_microdiode_semiconductor_kbpc5010` — held: Exact MDD drawing shows 28–30 mm square body, 11.5 mm maximum body thickness and flat tabs. KiCad KBPC_T STEP has 28.55 mm body and 11.1 mm above-board height, while catalogue claims 7.3 mm height; resolve exact height and footprint terminal/polarity mapping before a scale-accurate delivery.
- `electronic_diode_schottky_sod_323_infineon_bat60a` — held: Official Infineon BAT60A sheet recovered and marking white/3 and cathode marking identified. Its 1.6–1.9 mm body or 2.3–2.7 mm overall length disagrees with catalogue 2.1 mm. See DISPLAY_RENDER_INFINEON_BAT60A_RESEARCH.md.

### Package identity and footprint batch

- `electronic_diode_bridge_rectifier_gbu_mdd_microdiode_semiconductor_gbu808` — held: Exact MDD GBU8005–GBU810 p1 drawing specifies 21.8–22.2 mm body width; catalogue lists 10 x 5 mm and no machine footprint. Reconcile dimensions, footprint and orientation.
- `electronic_diode_bridge_rectifier_mbs_mdd_microdiode_semiconductor_mb6s_50mil` — held: MDD MB1S–MB10S p1 shows body 4.5–4.9 x 3.6–4.0 x 2.3–2.7 mm; catalogue 4.6 x 3.5 x 2.2 is slightly outside limits and selected Vishay MBLS STEP overall 6.2 x 5.1 x 1.625 mm differs from MBS drawing. Exact C2487 PDF retrieval returned HTTP 403; verify model and dimensions.
- `electronic_diode_schottky_dual_common_cathode_to_247s_vishay_intertech_vs_mbr6045wt_n3` — held: Exact Vishay VS-MBR6045WT-N3 datasheet specifies TO-247AC; catalogue title says TO-247S, gives 10 x 5 mm and no machine footprint. Resolve package and dimensions before display modelling.
- `electronic_diode_schottky_sod_123_ss14` — held: Generic SS14 has no manufacturer, datasheet or sourcing link; catalogue assigns SOD-123. Manufacturer evidence is needed to establish exact marking and confirm package.
- `electronic_diode_rectifier_sma_m4` — held: Generic M4 entry has no source datasheet, no machine footprint, and placeholder dimensions 10 x 5 mm inconsistent with SMA family; exact manufacturer evidence and dimensions required.

### Additional diode evidence batch

- `electronic_diode_bridge_rectifier_kbp_mdd_microdiode_semiconductor_kbp310` — held: Catalogue has LCSC C2496 but no local manufacturer drawing or KiCad machine footprint; dimensions 10 x 5 mm are unverified. Need exact KBP310 drawing, full body/lead geometry and terminal marks.
- `electronic_diode_bridge_rectifier_wom_mdd_microdiode_semiconductor_2w10` — held: Catalogue has LCSC C3064 but no exact 2W10 manufacturer document or KiCad machine footprint. Existing W06 round-body drawing is not evidence for 2W10; see DISPLAY_RENDER_MDD_BRIDGE_FAMILY_REVIEW.md.
- `electronic_diode_esd_0402_littelfuse_pesd0402` — held: PESD0402 alone does not establish an exact Littelfuse orderable or marking, and manufacturer document request returned HTTP 403. Need identify exact variant and appearance before matching the KiCad 0402 model.
- `electronic_diode_schottky_0402` — held: Generic entry has no represented manufacturer or orderable, no machine footprint, and placeholder 10 x 5 mm dimensions; source an exact matching 0402 device and drawing.
- `electronic_diode_switching_sod_523f_onsemi_1n4148wt` — held: Catalogue links C232841 PDF but server returns HTML; onsemi manufacturer PDF URL also returned HTML, and local 1N4148WS PDF is a different maker. Exact SOD-523F marking/drawing and missing footprint need confirmation.

### Diode manufacturer evidence batch

- `electronic_diode_esd_array_sot_353_nexperia_pesd3v3l4ug` — held: LCSC C70500 identified; exact manufacturer package drawing, marking and polarity orientation were not recovered. Verify the Nexperia SOT-353 appearance before using the KiCad model.
- `electronic_diode_schottky_dual_common_cathode_sot_523_diodes_incorporated_bas40t_05` — held: The entry identifies Diodes Incorporated BAS40T-05 but has no manufacturer PDF or machine footprint. Direct BAS40T manufacturer PDF attempts returned 404; confirm marking, body and pinout with exact document.
- `electronic_diode_schottky_sod_323_bat54w` — held: Generic BAT54W has no represented manufacturer, MPN record, or datasheet link. Obtain a specific SOD-323 manufacturer example and its code and polarity marking.
- `electronic_diode_schottky_sod_323_infineon_bat20j` — held: The named category gives Infineon BAT20J but source record has no explicit manufacturer, MPN or datasheet. Direct manufacturer URL attempts returned 404; obtain exact marking and package drawing.
- `electronic_diode_schottky_sod_523_1ss400` — held: LCSC C253164 and 1SS400SMT2R identified; direct ROHM candidate datasheet URLs returned 403/404. Confirm exact manufacturer and marking, polarity, and SOD-523 dimensions against the manufacturer drawing.

### Zener and TVS evidence batch

- `electronic_diode_zener_do_41_st_semtech_1n4753a` — held: Recovered manufacturer family PDF in parts_source/electronic_diode_zener_do_41_st_semtech_1n4731a/datasheet.pdf, pp1–2 explicitly covering 1N4753A: glass DO-41 body maximum length 4.2 mm, maximum diameter 2.8 mm, black cathode band and printed part number/ST brand. Catalogue records molded 5.2 x 2.7 mm. Resolve mismatch and construct reviewed glass model.
- `electronic_diode_switching_sod_123_onsemi_1n4148w` — held: Source record lacks explicit manufacturer, orderable, datasheet and machine footprint. Confirm exact onsemi orderable, SOD-123 package geometry, code and cathode before rendering.
- `electronic_diode_tvs_array_sot_143_nxp_prtr5v0u2x` — held: Catalog supplies SOT-143 footprint and NXP/Nexperia symbol, but no manufacturer source record or datasheet; Nexperia direct PDF retrieval returned HTTP 403. Need exact marking, pin 1 and footprint-to-package mapping.
- `electronic_diode_tvs_array_sot_23_6_protek_srv054pt7` — held: LCSC C85364 and SRV05-4-P-T7 identified, but no manufacturer drawing, top marking or selected machine footprint. Verify exact ProTek device and SOT-23-6 marking and pin orientation.
- `electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115` — held: Exact Nexperia PRTR5V0U2F,115 and C478118 identified, but manufacturer-hosted PDF returned 403 and machine footprint is missing. Need manufacturer drawing and top marking before modelling.

- `electronic_diode_tvs_sot_353_toshiba_df5a5_6lfu` — held: Exact Toshiba DF5A5.6LFU, C5445 and SOT-353 footprint identified; Toshiba datasheet URL returned HTTP 403, so top marking and body/terminal orientation remain unverified.

### LED and diode reconciliation

On 2026-12-10 the exact-ID ledger covers all 171 baseline LEDs: 43 delivered, 31 pre-existing renders left unchanged, 97 held. It covers all 146 baseline diodes: 26 delivered, 70 pre-existing renders left unchanged, 50 held. No LED or diode remains pending. A live process check found no active Python part-intake or action_make_all process; recheck held parts when new evidence arrives. Continue with connectors under the same rules.

### Connector batch: Harwin M20 housings

- `electronic_connector_header_2_54_mm_pitch_housing_1_pin_black_harwin_m20_1060100` — skipped: pre-existing model_3d_render.png; no mat added under user instruction. Existing appearance limitations are recorded in DISPLAY_RENDER_HARWIN_M20_HOUSING_1_5_REVIEW.md.
- `electronic_connector_header_2_54_mm_pitch_housing_2_pin_black_harwin_m20_1060200` — skipped: pre-existing model_3d_render.png; no mat added under user instruction. Existing appearance limitations are recorded in DISPLAY_RENDER_HARWIN_M20_HOUSING_1_5_REVIEW.md.
- `electronic_connector_header_2_54_mm_pitch_housing_3_pin_black_harwin_m20_1060300` — skipped: pre-existing model_3d_render.png; no mat added under user instruction. Existing appearance limitations are recorded in DISPLAY_RENDER_HARWIN_M20_HOUSING_1_5_REVIEW.md.
- `electronic_connector_header_2_54_mm_pitch_housing_4_pin_black_harwin_m20_1060400` — skipped: pre-existing model_3d_render.png; no mat added under user instruction. Existing appearance limitations are recorded in DISPLAY_RENDER_HARWIN_M20_HOUSING_1_5_REVIEW.md.
- `electronic_connector_header_2_54_mm_pitch_housing_5_pin_black_harwin_m20_1060500` — skipped: pre-existing model_3d_render.png; no mat added under user instruction. Existing appearance limitations are recorded in DISPLAY_RENDER_HARWIN_M20_HOUSING_1_5_REVIEW.md.

### Connector batch: remaining Harwin housings and contacts

- `electronic_connector_header_2_54_mm_pitch_housing_6_pin_black_harwin_m20_1060600` — skipped: pre-existing model_3d_render.png; no mat added under user instruction.
- `electronic_connector_header_2_54_mm_pitch_housing_8_pin_black_harwin_m20_1060800` — skipped: pre-existing model_3d_render.png; no mat added under user instruction.
- `electronic_connector_header_2_54_mm_pitch_housing_10_pin_black_harwin_m20_1061000` — skipped: pre-existing model_3d_render.png; no mat added under user instruction.
- `electronic_connector_header_2_54_mm_pitch_crimp_1_pin_socket_22_to_30_awg_gold_harwin_m20_1180042` — skipped: pre-existing model_3d_render.png; no mat added under user instruction.
- `electronic_connector_header_2_54_mm_pitch_crimp_1_pin_socket_22_to_30_awg_tin_harwin_m20_1180046` — skipped: pre-existing model_3d_render.png; no mat added under user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_dc_power_jack_2_1_mm_x_5_5_mm_panel_mount_solder_lug_switch_electronics_dc_022b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_18_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_23_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_24_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_25_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_header_2_54_mm_pitch_through_hole_26_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_27_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_28_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_29_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_30_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: JST SH side entry

- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_7_pin_jst_sm07b_srss_tb` — delivered: ivory housing and contacts reviewed against JST drawing; studio and millimetre mat full images and thumbnails inspected; mat delivery check passed.
- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_8_pin_jst_sm08b_srss_tb` — delivered: ivory housing and contacts reviewed against JST drawing; studio and millimetre mat full images and thumbnails inspected; mat delivery check passed.

### Connector batch: pre-existing legacy renders

- `electronic_connector_header_2_54_mm_pitch_through_hole_31_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_32_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_33_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_34_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_35_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_header_2_54_mm_pitch_through_hole_36_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_37_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_38_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_39_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_40_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_header_2_54_mm_pitch_through_hole_8_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_2_54_mm_pitch_through_hole_9_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_29_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_30_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_31_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_header_long_2_54_mm_pitch_through_hole_32_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_33_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_34_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_35_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_36_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_header_long_2_54_mm_pitch_through_hole_37_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_38_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_39_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_header_long_2_54_mm_pitch_through_hole_40_pin` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_gh_1_25_mm_pitch_crimp_1_pin_socket_26_to_30_awg_tin_jst_sshl_002t_p0_2` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_jst_ph_2_mm_pitch_crimp_1_pin_socket_24_to_28_awg_tin_jst_sph_002t_p0_5l` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_ph_2_mm_pitch_crimp_1_pin_socket_24_to_30_awg_tin_jst_sph_002t_p0_5s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_ph_2_mm_pitch_crimp_1_pin_socket_28_to_32_awg_tin_jst_sph_004t_p0_5s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_ph_2_mm_pitch_housing_14_pin_white_jst_phr_14` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_ph_2_mm_pitch_housing_15_pin_white_jst_phr_15` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_jst_ph_2_mm_pitch_housing_16_pin_white_jst_phr_16` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_crimp_1_pin_socket_28_to_32_awg_tin_jst_ssh_003t_p0_2_h` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_10_pin_white_with_protrusions_jst_shr_10v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_10_pin_white_without_protrusions_jst_shr_10v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_11_pin_white_with_protrusions_jst_shr_11v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_jst_sh_1_mm_pitch_housing_11_pin_white_without_protrusions_jst_shr_11v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_12_pin_white_with_protrusions_jst_shr_12v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_12_pin_white_without_protrusions_jst_shr_12v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_13_pin_white_with_protrusions_jst_shr_13v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_13_pin_white_without_protrusions_jst_shr_13v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_jst_sh_1_mm_pitch_housing_14_pin_white_with_protrusions_jst_shr_14v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_14_pin_white_without_protrusions_jst_shr_14v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_15_pin_white_with_protrusions_jst_shr_15v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_15_pin_white_without_protrusions_jst_shr_15v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_16_pin_white_with_protrusions_jst_shr_16v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_jst_sh_1_mm_pitch_housing_20_pin_white_with_protrusions_jst_shr_20v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_2_pin_white_with_protrusions_jst_shr_02v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_2_pin_white_without_protrusions_jst_shr_02v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_3_pin_white_with_protrusions_jst_shr_03v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_3_pin_white_without_protrusions_jst_shr_03v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_jst_sh_1_mm_pitch_housing_4_pin_white_with_protrusions_jst_shr_04v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_4_pin_white_without_protrusions_jst_shr_04v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_5_pin_white_with_protrusions_jst_shr_05v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_5_pin_white_without_protrusions_jst_shr_05v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_6_pin_white_with_protrusions_jst_shr_06v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_jst_sh_1_mm_pitch_housing_6_pin_white_without_protrusions_jst_shr_06v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_7_pin_white_with_protrusions_jst_shr_07v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_7_pin_white_without_protrusions_jst_shr_07v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_8_pin_white_with_protrusions_jst_shr_08v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_8_pin_white_without_protrusions_jst_shr_08v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: pre-existing legacy renders

- `electronic_connector_jst_sh_1_mm_pitch_housing_9_pin_white_with_protrusions_jst_shr_09v_s_b` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_sh_1_mm_pitch_housing_9_pin_white_without_protrusions_jst_shr_09v_s` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_xh_2_5_mm_pitch_crimp_1_pin_socket_22_to_26_awg_tin_jst_sxh_001t_p0_6n` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_xh_2_5_mm_pitch_crimp_1_pin_socket_22_to_28_awg_tin_jst_sxh_001t_p0_6` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.
- `electronic_connector_jst_xh_2_5_mm_pitch_crimp_1_pin_socket_26_to_30_awg_tin_jst_sxh_002t_p0_6` — skipped: Pre-existing legacy data/model_3d_render.png; preserved unchanged per user instruction.

### Connector batch: JST SH side entry

- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_9_pin_jst_sm09b_srss_tb` — delivered: ivory housing and contacts reviewed against JST drawing; studio and millimetre mat full images and thumbnails inspected; mat delivery check passed.
- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_10_pin_jst_sm10b_srss_tb` — delivered: ivory housing and contacts reviewed against JST drawing; studio and millimetre mat full images and thumbnails inspected; mat delivery check passed.
- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_11_pin_jst_sm11b_srss_tb` — delivered: ivory housing and contacts reviewed against JST drawing; studio and millimetre mat full images and thumbnails inspected; mat delivery check passed.


JST SH side-entry 12–14: drawing and geometry reviewed, full studio and mat images and mat thumbnails inspected, and local README/web and mat-current checks passed. Delivered:

- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_12_pin_jst_sm12b_srss_tb`
- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_13_pin_jst_sm13b_srss_tb`
- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_14_pin_jst_sm14b_srss_tb`

Held `electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_16_pin_jst_bm16b_srss_tb`: manufacturer table confirms it is a real 16-contact top-entry part, 18 mm body; exact 16-position geometry and footprint still need sourcing or construction.

Held `electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf`: JST GH family PDF pp3–5 does not list the MPN in the ID, and installed KiCad model is SM04B-GHS-TB. Need verify identity and dimensions before choosing model.


### JST SH right-angle 15 and 20 pin

Delivered after drawing, full studio and mat inspection, scale and local page delivery checks:
- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_15_pin_jst_sm15b_srss_tb`
- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_20_pin_jst_sm20b_srss_tb`


Held `electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_6_pin_wurth_electronics_61030621121`: Manufacturer datasheet URL returned HTTP 403 on 2026-12-10; source has conflicting dimensions (15.24 x 2.48 mm versus package body 7.62 x 5.08 mm) and no assigned footprint/model. Need exact drawing and matching geometry.


### Black JST SH 4 pin variants

Delivered after evidence, studio and mat inspection and local delivery checks:
- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb`
- `electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_black_jst_bm04b_srss_tb`


Held `electronic_connector_header_2_54_mm_pitch_through_hole_3_pin_socket_kinghelm_kh_2_54fh_1x3p_h8_5`: Exact Kinghelm drawing p1 specifies 3-position carrier B+0.4 = 8.02 +/-0.3 mm, 2.5 mm wide, 8.5 mm high, 3 mm tails of 0.64 x 0.4 mm. Assigned KiCad STEP measures only 7.62 mm overall along row; need a dimensionally matching model or controlled reconstruction.


### JST PH SM4 model holds

JST drawing checked; exact SMT models needed; see DISPLAY_RENDER_JST_PH_SM4_RESEARCH.md:
- `electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_2_pin_jst_s2b_ph_sm4_tb`
- `electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_3_pin_jst_s3b_ph_sm4_tb`
- `electronic_connector_jst_ph_2_mm_pitch_surface_mount_right_angle_4_pin_jst_s4b_ph_sm4_tb`
- `electronic_connector_jst_ph_2_mm_pitch_surface_mount_vertical_2_pin_jst_b2b_ph_sm4_tb`
