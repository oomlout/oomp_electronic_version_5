# CAD release checkpoint · 26 December 2026

**All 178 retries have saved reviews.** There are 81 complete library sets and 97 schematic-only approvals. No reviews remain blocked or pending. The 97 schematic-only parts still need verified footprints for PCB use.

[Per-part results and outstanding evidence](component_records/CAD_RELEASES.md) · [40 additional complete sets](component_records/CAD_RELEASES.png) · [30 custom schematic symbols](component_records/CAD_SYMBOLS.png) · [Sources and assumptions](component_records/CAD_2026_12_26_FOLLOWUP.md) · [Release procedure](TERRA_CAD_RETRY.md#releasing-a-reviewed-hold)

Of the original 178, 41 already had complete sets. The 137 remaining holds yielded 40 more complete sets and 97 symbols without footprints. These include 24 stock passive headers, 43 other stock symbols and 30 custom symbols. The 143 post-B1 assignments now have 46 complete sets and 97 approved subsets. The 678-row catalogue has 502 complete, 6 pilot complete, 147 approved subsets and 23 exempt.

The [fifth batch](component_records/CAD_2026_12_26_FOLLOWUP.md#fifth-batch--one-complete-set-and-thirteen-schematic-symbols) adds the EPM1270T144C5N library set and thirteen schematic symbols. Verify T144 pin assignments in Quartus before fabrication. Do not use the logical terminal names on schematic-only devices as numbered pad assignments.

The G-Switch uses surface-mount lands despite its historical through-hole ID. Verify actuator height and force before ordering. For MY1690X-16S, keep pin 5 isolated from external supplies and bypass pins 5, 9 and 15 individually. For AP4953GM, use a common net within each drain pair.

Keep the corrected names and `ic_function` fields for SN65LVDS32DR, SN74LVCR162245DGGR, ESP8285H16 and ESP-12S. The historical ID segments remain for stable references, queue history and short codes.

Two matching builds and visual review covered each new release. The focused CAD and drawer label checks passed 526 tests and 787 subtests. Full verification found zero consistency errors across 678 rows. Check device notes and the actual board process before fabrication.

Use the [release table](component_records/CAD_RELEASES.md) to plan footprint work separately. `python -B -X utf8 -m kicad_agents.cad_batches --requests` reports holds only and currently has none. Use `--orders` with an available purchase CSV for exact leads. Start a fresh [assignment](TERRA_CAD_SWARM.md) if new holds appear.

## Historical checkpoint · 25 December 2026

**Post-B1 finished.** All 143 assigned IDs have a saved outcome. Six are complete, 137 are held and zero are pending. The earlier Terra session completed TPS62067DSGR and TLP350(TP1,F) and held eleven. The follow-up completed TPS5430DDAR, ADS7128IRTER, PRTR5V0U2F,115 and SN74CBT3384APWRG4 and held another 126. Each hold retains its restrictions and prior evidence. The 178-ID retry now has 41 complete and 137 blocked, with zero open.

[Batch totals and findings for every ID](component_records/CAD_POST_B1_RESULTS.md) · [Six-part contact sheet](component_records/POST_B1_CAD_CONTACT_SHEET.png) · [Next 20-agent research goal](TERRA_CAD_SWARM.md)

The full queue verification found zero consistency errors across 678 rows. The focused suite passed 255 tests and eight subtests. The four new builds reproduced twice and matched independent contact tables. Board-level thermal, isolation, stencil and manufacturing checks remain separate. Resolve A1 before relying on purchasing and wiring data. Start from the new evidence requests. Do not resume a historical next ID or reset this pass.

## Historical checkpoint · 23 December 2026

B1 recheck completed: all **5 previously blocked fit-route IDs** are now complete: TPS62000DGSR, ADXL345, BMP388, L86-M33 and JST BM16B-SRSS-TB. The unfiltered retry queue moved from **148 blocked / 30 complete / 0 open** to **143 blocked / 35 complete / 0 open**. Each received exact reviewed assets, two matching builds, inspected KiCad previews, refreshed local file tables and a dry-run before recording. Evidence and manufacturing notes are in [B1 recheck](component_records/CAD_B1_RECHECK.md); [combined contact sheet](component_records/B1_CAD_CONTACT_SHEET.png). The recorder has an explicit blocked-only B1 allowlist and preserves historical evidence. Rounded SMD corners and mask margin have focused coverage. Full verification reports zero consistency errors; the relevant regression suite passed 220 tests and 748 subtests, plus 5 B1 geometry and guard tests. Stop after B1 for human inspection; remaining blocked IDs are outside this assignment.


Final continuation: all **131** IDs open at handoff investigated; the retry queue now has **0 open, 30 complete, 148 blocked**. The final six include the BQ24070 exact symbol and TI RHL footprint, repeat-built and visually inspected, and evidence-specific exposed-pad or assembly holds for SLB9670, CH343P, TPS5430, TPS62067 and ADS7128. The 130-investigation reporting point was crossed immediately before the final ADS7128 result. The BQ24070 guard permits only its exact reviewed assets; a negative test rejects a substituted footprint and checks that another TI power part stays guarded. The final focused suite passed **191 tests and 743 subtests**. The full queue verification reported **zero consistency errors**; physical sign-off remains separate. The final unfiltered retry query confirmed zero open IDs.

Twenty-fifth continuation: 125 investigations since the 131-open handoff, with **6 open, 29 complete and 143 blocked**. The latest five include verified 74LVX3245 dual-supply transceiver and LSM9DS1 IMU symbols with stock footprints, plus holds for SN74LVCH16245 DL pitch and span, TLP350 TP1 formed-lead and isolation evidence, and CH342F exposed-pad dimensions and stencil. Both completed parts have matching repeat builds, inspected previews and refreshed file tables; 58 focused tests and 734 subtests passed. Next: `electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670`.

Twenty-fourth continuation: 120 investigations since the 131-open handoff, with **11 open, 27 complete and 140 blocked**. Completed the SN75189ADR receiver and SN74CBTD3384DBR bus switch using exact reviewed symbols and stock footprints; both were rebuilt twice, visually inspected, checked for deterministic assets and had local file tables refreshed. The five latest outcomes comprise those two completions and blockers for SHOU HAN USB-C paired contacts and slots, SOT-886 mask evidence, and the APWRG4 archival ordering row. Focused retry and reviewed-master tests passed; per-record consistency checks report zero errors. Next: `electronic_ic_logic_16_bit_bus_transceiver_tri_state_ssop_48_300mil_texas_instruments_sn74lvch16245adlr`.

Twenty-third continuation: 115 investigations saved blocked since the 131-open handoff; **16 open, 25 complete and 137 blocked**. The latest five concern the Xinglight suffix and pin-map conflict, Ruilon lead-form tolerances, and ADXL345, L86 and BMP388 exact footprints and orientation. The L86 recommended land pattern uses oblong lands that the local rectangular SMD helper cannot reproduce; the ADXL345 and BMP388 require orientation-marked footprint review. No CAD assets released. Recorder dry runs, per-record consistency checks and 18 retry tests passed. Next: `electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073`.

Twenty-second continuation: 110 investigations saved blocked since the 131-open handoff; **21 open, 25 complete and 132 blocked**. The latest five need Toshiba SOL16 tolerance-based land qualification, Micron WB no-EP lands and source dimension correction, TPS62000 exact symbol and TI land qualification, CJ431 finished-hole clearance, and the cited Vishay TSOP4836 sheet and lens-compatible footprint. Existing restricted assets preserved. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_led_1010_rgb_ws2812b_xinglight_1010rgbc`.

Twenty-first continuation: 105 investigations saved blocked since the 131-open handoff; **26 open, 25 complete and 127 blocked**. The latest five need numbered board views and suitable shell geometry for three Jing USB-A connectors, MDD GBU808 clarification of a wider lead feature and finished holes, and the XC-7 fuse holder terminal pitch and opening envelope. Inspection corrected prior assumptions: the GBU drawing separately specifies a 1.20 x 0.56 mm lower blade and a wider feature, while the BLX-A 22 mm dimension is shown across the body rather than clearly between terminals. Existing restricted assets preserved. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_ic_driver_darlington_array_soic_16_toshiba_uln2003afwg`.

Twentieth continuation: 100 investigations saved blocked since the 131-open handoff; **31 open, 25 complete and 122 blocked**. The latest five require JZC-32F toleranced assembly fit, a numbered BMV080 mating-connector land pattern, a JST BM16B pattern with two mechanical solder lands, Winbond UX USON PCB land guidance, and CBI SOT-363 lead-to-land tolerance evidence. The existing approved CBI machine footprint remains retained. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_connector_usb_a_surface_mount_4_pin_shenzhen_jing_tuo_jin_electronics_912121a2023s10100`.

Nineteenth continuation: 95 investigations saved blocked since the 131-open handoff; **36 open, 25 complete and 117 blocked**. The latest five require XH-6A keyed numbering and finished-hole fit, QT200H1201 backlight polarity and flex termination clarification, and verified HF32F, HFD23 and HF49FD relay contact layouts and assembly fit. The HF49FD sheet identifies its contact and coil pairs; its maximum stated contact-blade diagonal slightly exceeds its nominal recommended hole before tinning. Existing restricted assets preserved. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jzc_32f_012_hs3_555`.

Eighteenth continuation: 90 investigations saved blocked since the 131-open handoff; **41 open, 25 complete and 112 blocked**. The latest five need the Kangnex two-pole numbered mating view, Jing single and stacked USB contact/shell views, and BOOMELE XH-3A and XH-5A latch numbering and finished-hole fit. Existing restricted assets preserved. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_connector_xh_2_5_mm_pitch_through_hole_6_pin`.

Seventeenth continuation: 85 investigations saved blocked since the 131-open handoff; **46 open, 25 complete and 107 blocked**. The latest five need numbered keyed views and toleranced tail/hole details for BOOMELE PH-3A, PH-4A, PH-5A and right-angle PH-6AW, plus the Kangnex four-pole plug-face mapping and mating clearance. PH-5A and PH-6AW individual sheet requests previously returned HTTP 403. Existing restricted assets preserved. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_connector_terminal_block_5_08_mm_pitch_right_angle_2_pin`.

Sixteenth continuation: 80 investigations saved blocked since the 131-open handoff; **51 open, 25 complete and 102 blocked**. The latest five need the Yageo antenna S2 electrical function and RF layout, HYG-9605B engineered polarity/lands, HND-2310B and HND-2319 polarity and lead-fit evidence, and the PH-2A keyed pin orientation and 0.80 mm holes. Existing restricted assets preserved. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_connector_jst_ph_2_mm_pitch_through_hole_3_pin_boomele_boom_precision_elec_ph_3a`.

Fifteenth continuation: 75 investigations saved blocked since the 131-open handoff; **56 open, 25 complete and 97 blocked**. The latest five require SK6812MINI-E reverse-mount land and identity confirmation, the Ruilon NTC rating and lead fit, actual Alps/XUNPU switch identity, the G-Switch SMD actuator suffix and compatible land, and Walsin filter winding/land evidence. Conflict-route open work is exhausted. Existing restricted assets preserved. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_antenna_3216_surface_mount_ceramic_yageo_ant3216ll00r2400a`.

Fourteenth continuation: 70 investigations saved blocked since the 131-open handoff; **61 open, 25 complete and 92 blocked**. The latest five require receiver and asynchronous-transceiver taxonomy migrations, the purchased ESP-12S module and consistent outline, ESP8285 orderable/category and EP review, and a decision between the IN-S126ATG top emitter and the bottom-emitter ID. Existing restricted assets preserved. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_e`.

Thirteenth continuation: 65 investigations saved blocked since the 131-open handoff; **66 open, 25 complete and 87 blocked**. The latest five require resolving the TXC/NDK crystal identity and size, exact 0.5 A Littelfuse lead dimensions, Xucheng 3F order-specific geometry, 5TE lead-forming or a suitable fuse footprint, and the C3130 single-clip versus pair representation. Existing restricted assets preserved. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_ic_interface_quad_lvds_line_driver_soic_16_texas_instruments_sn65lvds32dr`.

Twelfth continuation: 60 investigations saved blocked since the 131-open handoff; **71 open, 25 complete and 82 blocked**. The latest five need the actual 16x2 yellow LCD identity, MLT-8530 buzzer manufacturer drawing, a decision on the 4.7 uF A-case versus 47 uF B-case capacitor, the EasyC connector order code, and the I-PEX versus Hirose RF connector identity and pad variant. Existing restricted assets preserved. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_crystal_2016_surface_mount_4_pin_26_mhz_20_pf_txc_nx3225gd`.

Eleventh continuation: 55 investigations saved blocked since the 131-open handoff; **76 open, 25 complete and 77 blocked**. The latest five need the Lite-On LTR-507 actual PDF and pin count, AP4953GM numbered pin/land drawing, FDS4935BZ SO-8 dimensions, confirmation of conflicting Si7211 three/five-pin sources, and the actual ML414H manufacturer/tab suffix. Drawing-route open work is exhausted. No CAD assets released. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_display_lcd_character_16_by_2_backlight_yellow`.

Tenth continuation: 50 investigations saved blocked since the 131-open handoff; **81 open, 25 complete and 72 blocked**. The latest five need Toshiba TLP701 TP formed-lead lands and isolation review, Everlight EL817(B)-F ordering/lead confirmation, exact pin and optical drawings for ITR8105 and ITR8402-A, and the Hongfa C3631 relay layout. No CAD assets released. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01`.

Ninth continuation: 45 investigations saved blocked since the 131-open handoff; **86 open, 25 complete and 67 blocked**. The latest five require the complete C5393 USB layout, KBL608 rectangular lead cross-section and hole allowance, ProTek SRV05-4 terminal/land drawing, Altera EPM1270 T144 bank map, and Infineon IR2136 28-pin/clearance sheet. EPM1270 current source is 20 x 20 mm despite historical queue dimensions. No CAD assets released. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_ic_optocoupler_gate_driver_optocoupler_soic_6_toshiba_tlp701_tp_f`.

Eighth continuation: 40 investigations saved blocked since the 131-open handoff; **91 open, 25 complete and 62 blocked**. The latest five need HND-3015B mounting/polarity, exact C3409 2 x 50 geometry, Würth 61030621121 drawing, C7242 2 x 40 female style, and C3413 reverse-bend geometry. The Wurth drawing previously returned HTTP 403; the available in-app browser research tool is absent. No CAD assets released. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_connector_usb_a_through_hole_4_pin_right_angle_jing_extension_of_the_electronic_co_903_232a1011d10100`.

Seventh continuation: 35 investigations saved blocked since the 131-open handoff; **96 open, 25 complete and 57 blocked**. The latest five need an exact roller encoder contact and lug drawing, three purchased transistor identities and pin maps, and the applicable Vishay DG419 DY drawing and verified switch logic. Generic-route open work is exhausted. The DG419 display record cites another device's drawing; applicability remains unproven. No CAD assets released. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_buzzer_through_hole_jiangsu_huaneng_elec_hnd_3015b`.

Sixth continuation: 30 investigations saved blocked since the 131-open handoff; **101 open, 25 complete and 52 blocked**. The latest five require an RGB LED polarity and pad map, exact MQ sensor model and heater map, AM312 module revision and pinout, and manufacturer contact and land drawings for the 7.5 mm and 9.9 mm navigation switches. No assets released. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_switch_roller_encoder_through_hole_roller_encoder_switch`.

Fifth continuation: 25 investigations saved blocked since the 131-open handoff; **106 open, 25 complete and 47 blocked**. The latest five need an exact six-pin locking connector, edge SMA and board thickness, USB-C socket, 3225 crystal with case-terminal map, and 0806 inductor drawing respectively. USB-C's current generated dimensions are empty; the queue's old HRO dimensions are historical. No assets released. Recorder dry runs and per-record consistency checks passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_led_1205_rgb` via `python -B -X utf8 -m kicad_agents.cad_review --next 1`.

Fourth continuation: 20 investigations saved blocked since the 131-open handoff; **111 open, 25 complete and 42 blocked**. The latest five generic parts are an 8 mm electrolytic with unspecified mounting; a TRRS jack with unspecified switch map; a CR1220 holder with unspecified hole pattern; a 2 x 10 GNSS header with unspecified mate and pegs; and a 1.27 mm 2 x 5 socket with an explicitly rejected 1 x 3 through-hole reference. Obtain their purchased-part drawings before CAD selection. No assets were released. Recorder dry runs, per-record consistency checks and 18 `test_cad_retry.py` tests passed. Next: `electronic_connector_jst_1_25_mm_pitch_surface_mount_6_pin_locking_jst_smd_1_25_mm_6_locking`, using `python -B -X utf8 -m kicad_agents.cad_review --next 1`.

Third continuation: 15 investigations saved blocked since the 131-open handoff; **116 open, 25 complete and 37 blocked**. The latest five generic records require purchased identities: two microSD sockets need detect and shield drawings, the RocketScream micro-USB needs the actual connector drawing, and two electrolytics need mounting style and dimensions; the 680 uF record also has a 10 x 5 mm placeholder conflicting with its ID. No CAD was released. All recorder dry runs and per-record consistency checks passed, and `test_cad_retry.py` passed 18 tests. Next: `electronic_capacitor_8_mm_diameter_6_5_mm_tall_electrolytic_220_micro_farad_10_volt` via `python -B -X utf8 -m kicad_agents.cad_review --next 1`.

Second continuation: ten investigations since 131-open handoff, all blocked with individual evidence; **121 open, 25 complete and 32 blocked**. The second five are DAN-F10N (family order and conflicting pin-state table), NEO-F10N (order and verified masters), DSHP03TS-S (complete order and switch drawing), PTS636 (lead/ground variant) and MMBT4403 (purchase suffix). The in-app browser research tool was unavailable for the DSHP and MMBT checks; those records state that limitation. No CAD was released. Each recorder dry run and per-record consistency check passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit`, with `python -B -X utf8 -m kicad_agents.cad_review --next 1`.

Continuation: 131 open at start; five variant investigations saved blocked, leaving **126 open, 25 complete and 27 blocked**. HEF4014BT needs suffix equivalence and a synchronous symbol; TLP185 needs its complete order code and tolerance-aware lands; INA228 needs purchase identity and correction of its reversed source pin metadata; LBMF1608 needs purchase confirmation and land evidence; JZC-33F needs suffix, view and hole-fit evidence. Existing restrictions and assets were preserved. Each recorder dry run and per-record consistency verification passed; `test_cad_retry.py` passed 18 tests. Next: `electronic_sensor_gnss_module_u_blox_dan_f10n` via `python -B -X utf8 -m kicad_agents.cad_review --next 1`.

[Retry guide](TERRA_CAD_RETRY.md) · [Live results and exact evidence](../queue/terra_cad_review.csv) · [Retry order](../queue/terra_cad_retry.csv)

Of 178 retries, **25 complete, 22 blocked and 131 open**. The full review has 446 complete, 6 pilot_complete, 50 partial_approved, 23 not_applicable, 22 blocked and 131 open. Preserve restrictions, partial approvals and assembly checks. No shared publication.

Run `python -B -X utf8 -m kicad_agents.cad_review --next 5` for the live group. Next at this checkpoint is `electronic_ic_logic_parallel_in_serial_out_shift_register_soic_16_nexperia_hef4014bt`.

| Batch | Complete | Blocked | Open after | Review and validation |
|---|---:|---:|---:|---|
| 2 | 2 | 3 | 151 | TJA1020T/CM,118 and AT93C86A-10SU-2.7-T passed two builds, previews and geometry checks. Four tests including incorrect suffixes passed. All 678 rows verified. PCA9554PW, AP7361C and ACS712 need purchase identification. See queue for land and EP issues. |
| 3 | 0 | 5 | 146 | Five holds with individual evidence. Corrected C3408 nominal length from 127 to 63.50 mm and regenerated diagrams and local page. Two restricted builds agreed, all five recorder checks and four focused tests passed. Pin fit remains unproven. |
| 4 | 0 | 5 | 141 | Compared five BOOMELE headers with the captured listings, linked drawings and stock pads. Five holds for fit and mating evidence. All five recorder checks and 21 focused tests passed. Full verification after batch 3 passed. |
| 5 | 0 | 5 | 136 | Four IDC diagrams and names now use the documented dimensions and counts. C2275 fallback disabled. Five restricted double builds and recorder checks passed. No KiCad previews available on these holds. Eleven focused tests passed. All 678 rows verified after batch 4. |
| 6 | 4 | 1 | 131 | Four complete with repeated builds, preview and geometry checks. R3000 C2485, SP3232EBEN-L/TR and both TI SSOP orders have supplier and order guards. Wrong code, wrong package and displaced pad cases tested. C7127 dimensions corrected with identity still held. All five recorder checks and 127 tests passed. Batch 5 broader run passed 200 tests, 734 subtests and verification of all 678 rows. |

# CAD retry paused after five variant reviews · 23 December 2026

The [retry queue](../queue/terra_cad_retry.csv) has **19 complete, 3 blocked and 156 open**. The [live review](../queue/terra_cad_review.csv) has 440 complete, 6 pilot_complete, 50 partial_approved, 23 not_applicable, 3 blocked and 156 open. All 678 rows passed consistency verification. Physical sign-off remains separate.

TJA1040T/CM,118 and TJA1050T/CM,118 passed repeat builds, pin and geometry checks, preview inspection and two focused tests. Both use exact order codes, custom symbols and a stock SOIC-8 pad layout with a larger courtyard. The review queue records the remaining evidence needed for MY1690X-16S (manufacturer and pitch), CY8CMBR3102 (purchased suffix and pin modes) and CH340E (identity, V3 mode and pitch).

When resumed, run `python -B -X utf8 -m kicad_agents.cad_review --next 5` and follow the [retry guide](TERRA_CAD_RETRY.md). The next batch starts with TJA1020T/CM,118. Preliminary research only, no second-batch changes saved. Preserve existing restrictions and approvals.

# Previous progress · CAD retry and stock DIP decision · 23 December 2026

[Retry guide](TERRA_CAD_RETRY.md) · [Pilot evidence](component_records/CAD_RETRY_PILOTS.md) · [178 tasks](../queue/terra_cad_retry.csv) · [Live results](../queue/terra_cad_review.csv)

There are 438 complete, 6 pilot_complete, 50 partial_approved, 23 not_applicable and **161 open**. All 678 rows are accounted for. Of the former 178 blocked, 17 are now complete and 161 are back in review with earlier evidence preserved. The administrative blocked count of zero does not resolve those 161. One open record still has a protected partial approval. Existing guards stay in force.

Use `python -B -X utf8 -m kicad_agents.cad_review --next 5`. Remaining work at handoff is 40 variant, 24 generic, 19 drawing, 22 conflict, 22 pinout, 20 fit, 7 symbol and 7 thermal. Continue by exact ID. The DIP decision also completed four previously approved symbol-only rows outside the retry. The 34 affected DIP ICs use stock footprints with original holes and courtyard. Check placement, finished-hole fit and insulation at board level. No shared package was published.

Validation covered 226 tests and 730 subtests. All 678 queue rows passed consistency checks. All 46 changed parts have local preview links and were rebuilt in isolation. [Copy the Goal prompt](TERRA_CAD_RETRY_GOAL.md).

# Previous progress — eight package groups, 23 December 2026

The [live queue](../queue/terra_cad_review.csv) has **417 complete, 6 pilot_complete, 54 partial_approved, 23 not_applicable, 0 open and 178 blocked**. Of 85 candidates, 62 blocked and 11 partial rows became complete, two gained approved footprints, nine XSD heatsinks became optional and one remains blocked. There are 232 partial or blocked entries across the full queue.

Read the [package decisions and drawing index](component_records/CAD_EIGHT_GROUPS.md) before reopening these groups. SE5218 and SE5218ALG need confirmed order codes and pinouts. Si7211-B-00-IV has a three-pin versus five-pin identity conflict. Keep the TO-220 drill warning, generic header assumptions and socket fit conditions visible. Use the recorded KiCad defaults for the selected SOT-23-5 and TO-220 parts.

The 678-row verification returned zero consistency errors. Seven focused test files passed 134 tests. A temporary KiCad library contained 223 assets across 84 records with zero review issues. No shared library rebuild was performed. Preserve the known shared-packaging issue for unrelated `needs_review` assets.

---

# Previous progress: MDD DB107 bridge polarity corrected

Live queue: **344 complete, 6 pilot_complete, 63 partial_approved, 14 not_applicable, 0 open and 251 blocked**. Three outcomes since the 275-outcome checkpoint. The MDD DB107 and DB107S manufacturer diagrams each specify **1 positive, 2 negative, 3 and 4 AC**; earlier blocker notes incorrectly described 2/3 as AC and 4 as negative. Both entries now have an independently approved `Device:D_Bridge_+-AA` symbol; their through-hole DB and surface-mount DBS footprints respectively still need mechanical review. See `component_records/MDD_DB107_CAD_EVIDENCE.md`. Their contact sheets were visually reviewed: [DB107](../parts/electronic_diode_bridge_rectifier_db_mdd_microdiode_semiconductor_db107/data/kicad/contact_sheet.png) and [DB107S](../parts/electronic_diode_bridge_rectifier_dbs_mdd_microdiode_semiconductor_db107s/data/kicad/contact_sheet.png).

Five focused tests passed, repeat exact builds preserved symbol hashes, and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 entries. All entries have received an initial outcome; 314 remain partial or blocked. Preserve the known `needs_review` shared-packaging issue.

---

# Previous progress: Vishay TO-247AC Schottky symbol approved

Live queue: **344 complete, 6 pilot_complete, 61 partial_approved, 14 not_applicable, 0 open and 253 blocked**. One outcome since the 275-outcome checkpoint. Vishay VS-MBR6045WT-N3 has an independently approved common-cathode Schottky symbol: pins 1 and 3 are anodes, pin 2 and the metal base are cathode. The exact manufacturer sheet identifies TO-247AC while the legacy ID and symbol label say TO-247S; resolve that naming discrepancy and obtain Vishay mechanical document 79523 before footprint approval. Its contact sheet is [here](../parts/electronic_diode_schottky_dual_common_cathode_to_247s_vishay_intertech_vs_mbr6045wt_n3/data/kicad/contact_sheet.png).

Three focused symbol tests passed, the preview was visually reviewed, and an exact repeat build preserved its hash and passed `library_current`. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Candidate TO-220 finished-hole calculations and their assumptions are recorded in `component_records/TO220_POWER_SCHOTTKY_CAD_EVIDENCE.md`; they do not approve a footprint. Preserve the known `needs_review` shared-packaging issue.

---

# 275-outcome checkpoint: two TO-220 Schottky symbols approved

Live queue: **344 complete, 6 pilot_complete, 60 partial_approved, 14 not_applicable, 0 open and 254 blocked**. This completes 25 outcomes since the previous 250-outcome checkpoint. Two previously blocked parts, onsemi MBR1545CTG and ST STPS20S100CT, have independently approved three-lead common-cathode Schottky symbols. In both, pins 1 and 3 are anodes, pin 2 is cathode and the metal tab is electrically connected to cathode. Their footprints remain unapproved: maximum lead diagonals of 1.088 mm and 1.124 mm respectively do not establish fit in the stock 1.1 mm drill. Finished-hole tolerance, annulus, lead-position tolerance and maximum assembly courtyard still require a defensible solution. See `component_records/TO220_POWER_SCHOTTKY_CAD_EVIDENCE.md`.

Three focused diode tests passed; both symbol contact sheets were visually inspected: [onsemi](../parts/electronic_diode_schottky_dual_common_cathode_to_220_onsemi_mbr1545ctg/data/kicad/contact_sheet.png) and [ST](../parts/electronic_diode_schottky_dual_common_cathode_to_220_stmicroelectronics_stps20s100ct/data/kicad/contact_sheet.png). Repeat exact builds preserved symbol hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 entries. There are 314 partial or blocked entries remaining. Preserve the known `needs_review` shared-packaging issue.

---

# Previous progress: MDD SM4007PL completed; onsemi MBR120 symbol approved

Live queue: **344 complete, 6 pilot_complete, 58 partial_approved, 14 not_applicable, 0 open and 256 blocked**. Twenty-three outcomes since the 250-outcome checkpoint. MDD SM4007PL is complete: exact SOD-123FL identity, cathode polarity and 1.2 mm square reference lands at 3.2 mm centres are verified. A guarded official-footprint adaptation adjusts the cathode silk clear of copper and expands the maximum-envelope courtyard; separate hand-solder is optional and unavailable. onsemi MBR120VLSFT1G has an independently approved Schottky symbol. Its case 498 drawing supplies recommended lands but excludes unspecified mould protrusions from its body dimensions, so footprint and courtyard remain unapproved. See `component_records/MDD_SM4007PL_CAD_EVIDENCE.md` and `component_records/ONSEMI_MBR120VLSF_CAD_EVIDENCE.md`.

Five focused diode tests passed; the [MDD contact sheet](../parts/electronic_diode_rectifier_sod_123fl_mdd_microdiode_semiconductor_sm4007pl/data/kicad/contact_sheet.png) and [onsemi symbol](../parts/electronic_diode_schottky_sod_123fl_onsemi_mbr120vlsft1g/data/kicad/contact_sheet.png) were visually checked. Repeat exact builds preserved all asset hashes and `library_current` passed. The full `python -B -X utf8 -m kicad_agents.cad_review --verify` rerun after queue updates returned **zero consistency errors** across 678 entries. Preserve the known `needs_review` shared-packaging issue.

---

# Previous progress: Hottech 1N5819WS completed

Live queue: **343 complete, 6 pilot_complete, 57 partial_approved, 14 not_applicable, 0 open and 258 blocked**. Twenty-one outcomes since the 250-outcome checkpoint. Hottech 1N5819WS now has combined reviewed CAD: the cathode-marked SOD-323 footprint and Schottky symbol use the same pin convention, and both retained footprint selections are adapted to the manufacturer's 0.70 mm square reference lands at 2.15 mm centres. The guarded transform expands the courtyard around the maximum outline and rejects a changed source geometry. Both footprints are identical, not separate extended hand designs. The drawing's inconsistent metric/inch minimum lead span is recorded without selecting either value; the manufacturer reference land pattern is used. See `component_records/HOTTECH_1N5819WS_CAD_EVIDENCE.md`.

Four focused Hottech and IR2156 tests passed. The updated [contact sheet](../parts/electronic_diode_schottky_sod_323_guangdong_hottech_1n5819ws/data/kicad/contact_sheet.png) was visually checked. A repeat build preserved all asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. The linked datasheets for 1SS404, BZT52C18S, MMSZ5248BS and MMSZ5250BS name Jiangsu Changjiang, while their catalogue entries name Jiangsu Changjing; the relationship needs confirmation before those sheets establish supplier identity. Existing partial assets remain. Preserve the known `needs_review` shared-packaging issue.

---

# Previous progress: Hottech 1N5819WS symbol added to approved partial CAD

Live queue: **342 complete, 6 pilot_complete, 58 partial_approved, 14 not_applicable, 0 open and 258 blocked**. Twenty outcomes since the 250-outcome checkpoint. Hottech 1N5819WS now has an independently approved Schottky symbol, with pin 1 cathode and pin 2 anode following the retained footprint convention; the manufacturer identifies polarity but gives no numeric terminal assignments. The existing machine and hand footprints are unchanged and not yet approved as a combined set. The manufacturer suggests 0.7 mm square lands at 2.15 mm centres; the existing lands are 0.60 × 0.45 mm at 2.10 mm centres. Its drawing also has an inconsistent minimum lead-span conversion. See `component_records/HOTTECH_1N5819WS_CAD_EVIDENCE.md` for the measurements and possible footprint adaptation.

Three focused Hottech and IR2156 tests passed. The [Hottech contact sheet](../parts/electronic_diode_schottky_sod_323_guangdong_hottech_1n5819ws/data/kicad/contact_sheet.png) was visually reviewed. A repeat build preserved all asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. The IR2156 drawing lacks suggested lands; its lead-position and courtyard measurements are recorded in `component_records/INFINEON_IR2156_CAD_EVIDENCE.md`. The BAT54C supplier name in its linked sheet differs from the distributor identity and needs reconciliation. Preserve the known `needs_review` shared-packaging issue.

---

# Previous progress: IR2156 symbol added to approved partial CAD

Live queue: **342 complete, 6 pilot_complete, 58 partial_approved, 14 not_applicable, 0 open and 258 blocked**. Nineteen outcomes since the 250-outcome checkpoint. Infineon IR2156STRPBF now has an independently reviewed 14-pin ballast-controller symbol; its previously approved machine and hand footprints were retained byte-for-byte. The symbol is not bound to a footprint: confirm actual lead placement, land compatibility and maximum-body courtyard before combined approval. See `component_records/INFINEON_IR2156_CAD_EVIDENCE.md`. Default silk accepted and fallback disabled.

Eight focused tests passed, and the [contact sheet](../parts/electronic_ic_driver_cfl_controller_soic_14_infineon_ir2156strpbf/data/kicad/contact_sheet.png) was visually reviewed. Repeat build preserved all three asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. The cached manufacturer-document search found no TI P0008/R-PDIP-T8 mechanical drawing for the SN75451BP; its symbol-only partial remains. Continue investigating blocked and partial families. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: TI SN75453BDR OR driver completed

Live queue: **342 complete, 6 pilot_complete, 58 partial_approved, 14 not_applicable, 0 open and 258 blocked**. Eighteen outcomes since the 250-outcome checkpoint. TI SLRS021E confirms SN75453BDR as SOIC D with two OR channels, open-collector outputs and eight pins. A guarded 74LS32 OR graphic now preserves the logic, maps its pins and changes outputs to open collector; the reviewed TI D0008A lands and maximum-body courtyard are used. Optional separate hand footprint unavailable; default silk accepted and project fallback disabled. See `component_records/TI_SN75453B_CAD_EVIDENCE.md`.

Five focused AND/OR driver tests passed. The [SN75453BDR contact sheet](../parts/electronic_ic_driver_dual_peripheral_driver_soic_8_texas_instruments_sn75453bdr/data/kicad/contact_sheet.png) was visually reviewed. Repeat build preserved both asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. ST TL431 partials remain partial: another ST device's recommended SO-8 lands appear compatible, but their applicability to the exact TL431 package is not established; see `component_records/TL431_SO8_SYMBOL_RESEARCH.md`. Continue investigating blocked and partial families. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: three TI SOIC shunt regulators completed

Live queue: **341 complete, 6 pilot_complete, 58 partial_approved, 14 not_applicable, 0 open and 259 blocked**. Seventeen outcomes since the 250-outcome checkpoint. TI TL431AIDR, TL431CDR and TLV431AIDR now have combined approved CAD: their individually netlisted four-anode symbols and existing machine and hand lands are preserved, and both identical footprints receive the D0008A maximum-body courtyard. TI's example lands are compatible with the standard KiCad lands; default official silk is accepted. TLV431's reference voltage and ratings differ from TL431, and TI lists TLV431AIDR as not recommended for new designs. Two ST family parts remain partial pending their own mechanical compatibility review. Evidence is in `component_records/TL431_SO8_SYMBOL_RESEARCH.md`.

Nine focused tests passed, including actual KiCad netlists, pad and courtyard checks. The [TLV431AIDR contact sheet](../parts/electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tlv431aidr/data/kicad/contact_sheet.png) was visually reviewed. Repeat builds preserved all asset hashes and `library_current` passed for the three parts. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Continue investigating blocked and partial families. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: five TL431-family symbols added

Live queue: **338 complete, 6 pilot_complete, 61 partial_approved, 14 not_applicable, 0 open and 259 blocked**. Fourteen outcomes since the 250-outcome checkpoint. ST TL431ACDT and TL431IDT, TI TL431AIDR and TL431CDR, and TI TLV431AIDR retain their previously approved machine and hand footprints unchanged and now have independently approved symbols. The guarded TL431D adaptation replaces its literal grouped anode number with four individually numbered stacked pins. KiCad CLI netlists for all five generated symbols confirm anodes 2, 3, 6 and 7 on one net, cathode 1 and reference 8. Combined symbol/footprint compatibility remains to be reviewed; no symbol is bound to a footprint. Exact orderables, package evidence and the TLV431's distinct ratings are recorded in `component_records/TL431_SO8_SYMBOL_RESEARCH.md`.

Thirteen focused tests passed, including generated-symbol netlists and the master guard. The representative [TLV431AIDR contact sheet](../parts/electronic_ic_power_management_shunt_regulator_soic_8_texas_instruments_tlv431aidr/data/kicad/contact_sheet.png) was visually reviewed. All five builds pass `library_current`; full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Continue investigating blocked and partial families. Preserve the known `needs_review` shared-packaging issue.

---

# Latest research: TL431 family stacked anodes

An independent KiCad CLI prototype demonstrated that four individually numbered, coincident anode pins export to the same net for SO-8 TL431-family devices. Existing independently approved footprints are unchanged; **no additional CAD has been approved**. The ST and TI pinout evidence, five candidate parts, prototype path and remaining validation are recorded in `component_records/TL431_SO8_SYMBOL_RESEARCH.md`. Continue with a guarded adaptation and generated-symbol netlist tests, then verify exact identities and mechanical compatibility before changing decisions. A search of cached datasheets found no MS-013 land-pattern page for the three partial Infineon SOIC-16 drivers. Queue counts remain **338 complete, 6 pilot_complete, 61 partial_approved, 14 not_applicable, 0 open and 259 blocked**. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: TI SN75451BP symbol approved

Live queue: **338 complete, 6 pilot_complete, 61 partial_approved, 14 not_applicable, 0 open and 259 blocked**. Nine outcomes since the 250-outcome checkpoint. TI SLRS021E confirms SN75451BP's exact PDIP orderable, dual AND function, open-collector outputs and eight-pin assignment. Its guarded 74LS09 adaptation is approved as a symbol-only partial; no footprint is selected and project fallback is disabled. The exact TI P0008 mechanical drawing and finished-hole/land fit still need evidence. See `component_records/TI_SN75451B_CAD_EVIDENCE.md`.

Fourteen focused tests passed; the [contact sheet](../parts/electronic_ic_driver_dual_peripheral_and_gate_driver_dip_8_texas_instruments_sn75451bp/data/kicad/contact_sheet.png) was visually reviewed. A repeat build preserved the symbol hash and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Continue investigating blocked and partial families. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: TI SN75451BDR dual AND driver completed

Live queue: **338 complete, 6 pilot_complete, 60 partial_approved, 14 not_applicable, 0 open and 260 blocked**. Eight outcomes since the 250-outcome checkpoint. TI SLRS021E confirms the exact SN75451BDR SOIC orderable, two AND channels, open-collector outputs and pin assignments. A guarded 74LS09 adaptation retains two AND gates, corrects channel and supply numbering, and removes alternate graphics. The standard SOIC lands demonstrably cover the D0008A example with 0.025 mm less toe extension; a guarded courtyard covers maximum body and flash. The optional separate hand footprint is unavailable. See `component_records/TI_SN75451B_CAD_EVIDENCE.md`. Default silk is accepted, project fallback disabled and outputs require an appropriate load or pull-up. Related SN75451BP PDIP remains blocked on TI P0008 mechanical evidence; its electrical pinout is the same and can be independently approved.

Thirteen focused tests passed. The corrected [contact sheet](../parts/electronic_ic_driver_peripheral_driver_soic_8_texas_instruments_sn75451bdr/data/kicad/contact_sheet.png) was visually reviewed. An exact second build preserved both asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Continue investigating blocked and partial families. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: IR2117 high-side driver completed

Live queue: **337 complete, 6 pilot_complete, 60 partial_approved, 14 not_applicable, 0 open and 261 blocked**. Seven outcomes since the 250-outcome checkpoint. IR2117STRPBF now has a guarded IR2111-derived symbol: pin 4 is unassigned rather than LO, pin 5 is unassigned, and the remaining six pins match Infineon PD60146 rev O p. 5. Infineon p. 17 supplies the MS-012AA recommended lands. Both previously approved machine and hand selections are retained and improved to those lands and a maximum-envelope courtyard; they are identical and not separate extended-pad designs. See `component_records/INFINEON_IR2117_CAD_EVIDENCE.md`. Default official silk is accepted; high-voltage and bootstrap clearances are circuit-specific. Project fallback remains disabled.

Seventeen focused tests passed. The [contact sheet](../parts/electronic_ic_driver_high_side_gate_driver_soic_8_infineon_ir2117strpbf/data/kicad/contact_sheet.png) was visually reviewed. A second exact build preserved all asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Continue investigating blocked and partial families. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: six Infineon SOIC-8 drivers completed

Live queue: **336 complete, 6 pilot_complete, 61 partial_approved, 14 not_applicable, 0 open and 261 blocked**. Six outcomes since the 250-outcome checkpoint. IR2101STRPBF, IR2103STRPBF, IR2104STRPBF, IR2108STRPBF, IR2109STRPBF and IR2184STRPBF retain their individually verified symbols and now use the manufacturer MS-012AA recommended lands (1.78 x 0.72 mm, 1.27 mm pitch and 6.46 mm span) with a conservative courtyard. Exact order codes and product evidence are documented in the existing display research and `component_records/INFINEON_IR2103_FAMILY_CAD_EVIDENCE.md`. Default official silkscreen is accepted and separate hand-solder variants are optional. High-voltage and bootstrap clearances remain circuit-specific design checks.

Twenty-five focused tests passed; the six contact sheets were visually checked, including [IR2103](../parts/electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2103strpbf/data/kicad/contact_sheet.png) and [IR2184](../parts/electronic_ic_driver_half_bridge_gate_driver_soic_8_infineon_ir2184strpbf/data/kicad/contact_sheet.png). Exact second builds preserved asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Continue investigating blocked and partial families. Preserve the known `needs_review` shared-packaging issue.

---

# 250-outcome checkpoint: Infineon PDIP drivers

Live queue: **330 complete, 6 pilot_complete, 67 partial_approved, 14 not_applicable, 0 open and 261 blocked**. Twenty-five review or revisit outcomes since the 225-outcome checkpoint. Since the previous entry, completed IR2110PbF, IR2112PbF and IR2113PbF using their exact full-lead 14-pin manufacturer drawings and separately verified symbols; the -1/-2 packages omit leads and are excluded. Also completed IR2520DPbF's footprint while retaining its previously approved ballast-controller symbol. The reusable guarded MS-001AC and MS-001AB adaptations use 1.0 mm finished holes and maximum-body/protrusion courtyards. Fabrication must meet the finished-hole specification; circuit-specific high-voltage clearances and layout remain designer checks. Default official silkscreen is accepted. See `component_records/INFINEON_IR211X_PDIP_CAD_EVIDENCE.md`, `INFINEON_IR2520D_PDIP_CAD_EVIDENCE.md` and `INFINEON_IR2101_PDIP_CAD_EVIDENCE.md`.

Twenty-three focused family and recheck regression tests passed. The four contact sheets were visually inspected, including [IR2110](../parts/electronic_ic_driver_half_bridge_gate_driver_dip_14_infineon_ir2110pbf/data/kicad/contact_sheet.png) and [IR2520D](../parts/electronic_ic_driver_fluorescent_ballast_controller_dip_8_infineon_ir2520dpbf/data/kicad/contact_sheet.png); exact second builds preserved all asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Continue investigating blocked and partial families against exact order codes and manufacturer lands. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: IR2153PbF PDIP completed

Live queue: **326 complete, 6 pilot_complete, 68 partial_approved, 14 not_applicable, 0 open and 264 blocked**. Twenty-one review or revisit outcomes since the 225-outcome checkpoint. Manufacturer IR2153(D)(S) datasheet pp. 5, 7 and 9 verify the non-D IR2153PbF order code, oscillator pinout and the same MS-001AB PDIP drawing as IR2101PbF. The guarded DIP-8 footprint adaptation uses 1.0 mm finished holes and a maximum-body/protrusion courtyard. See `component_records/INFINEON_IR2101_PDIP_CAD_EVIDENCE.md`. Default official silk is accepted; fabrication must meet the finished-hole specification and board-specific high-voltage clearances remain designer checks.

Twelve focused tests passed. The contact sheet was visually inspected; the exact second build preserved asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. IR2110/13 datasheet p. 16 shows 14-lead MS-001AC, with 20.19 mm maximum length, the same lead maximum and positional tolerance; inspect exact pin maps and IR2112's own drawing before adapting the DIP-14 master. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: IR2101PbF PDIP completed

Live queue: **325 complete, 6 pilot_complete, 68 partial_approved, 14 not_applicable, 0 open and 265 blocked**. Twenty review or revisit outcomes since the 225-outcome checkpoint. Manufacturer IR2101(S)/IR2102(S) datasheet pp. 5, 13 and 14 confirm the exact IR2101PbF ordering option, pinout and MS-001AB package. A guarded adaptation of the official DIP-8 footprint enlarges finished holes to 1.0 mm for the maximum lead plus positional tolerance and expands the courtyard around the maximum body and protrusions. The manufacturer's default silk is accepted. Fabrication must meet the finished-hole specification; circuit-specific high-voltage clearance and layout remain designer checks. See `component_records/INFINEON_IR2101_PDIP_CAD_EVIDENCE.md`.

Eleven focused geometry and family tests passed. The contact sheet was visually inspected; the exact second build preserved asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Recheck IR2153PbF and the IR2110/12/13 PDIP family against their own package drawings and pinouts; previous 0.8 mm hole-fit statements did not account for positional tolerance. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: IR2111SPbF footprint completed

Live queue: **324 complete, 6 pilot_complete, 68 partial_approved, 14 not_applicable, 0 open and 266 blocked**. Nineteen review or revisit outcomes since the 225-outcome checkpoint. Manufacturer IR2111(S) datasheet p. 15 confirms the exact lead-free SOIC order code; p. 4 confirms pin 5 is unassigned, and p. 14 specifies the same MS-012AA 1.78 x 0.72 mm lands, 1.27 mm pitch and 6.46 mm span. The guarded manufacturer-land transform and conservative courtyard are applied to this exact part. Default official silkscreen is accepted. See `component_records/INFINEON_IR2103_FAMILY_CAD_EVIDENCE.md`.

Nine focused geometry, pinout and family tests passed. The contact sheet was visually inspected; the exact second build preserved asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. The next candidate group is the blocked IR PDIP drivers, whose prior records require rechecking the actual manufacturer outline, drill fit, pinout and maximum-body courtyard. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: IRS2103STRPbF footprint completed

Live queue: **323 complete, 6 pilot_complete, 69 partial_approved, 14 not_applicable, 0 open and 266 blocked**. Eighteen review or revisit outcomes since the 225-outcome checkpoint. Manufacturer IRS2103 datasheet p. 14 confirms the exact order code; p. 12 gives MS-012AA lands of 1.78 x 0.72 mm, 1.27 mm pitch and 6.46 mm overall span. A guarded transform applies those dimensions and a conservative maximum-body/protrusion courtyard to the verified SOIC-8 master. The resulting symbol and machine footprint are complete, with no separate hand variant. The footprint does not replace design-specific high-voltage and bootstrap layout checks. See `component_records/INFINEON_IR2103_FAMILY_CAD_EVIDENCE.md`; default official silk is accepted.

Nine focused geometry and family tests passed. The contact sheet was visually inspected; the exact second build preserved both asset hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. IR2111 datasheet p. 15 also explicitly confirms IR2111SPbF; evaluate it next against its own p. 14 land drawing and the reusable transform. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: six additional Infineon driver symbols

Live queue: **322 complete, 6 pilot_complete, 70 partial_approved, 14 not_applicable, 0 open and 266 blocked**. Seventeen review or revisit outcomes since the 225-outcome checkpoint. IR2101STRPBF, IR2104STRPBF, IR2108STRPBF, IR2109STRPBF, IR2111SPBF and IR2184STRPBF have individually checked manufacturer SOIC pinouts and distinct approved KiCad symbols. IR2111 pin 5 is unassigned; IR2184 places VCC at pin 5. The exact ordering suffix and physical footprint remain subject to the manufacturer evidence, courtyard, land and high-voltage checks in `component_records/INFINEON_IR2103_FAMILY_CAD_EVIDENCE.md`. The installed JEITA SOIC alternative also narrows its courtyard to x ±2.20 mm, so it does not resolve the conservative side-protrusion concern. Default official silkscreen is accepted.

Eight focused family tests passed. All six symbols were rendered and visually checked in `component_records/INFINEON_GATE_DRIVER_SYMBOLS_CONTACT.png`; exact rebuilds preserved their hashes and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Continue revisiting blocked groups; generic multirow headers lack exact identity and numbering evidence. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: Infineon gate-driver blocked-group revisit

Live queue: **322 complete, 6 pilot_complete, 64 partial_approved, 14 not_applicable, 0 open and 272 blocked**. Eleven review or revisit outcomes since the 225-outcome checkpoint. After finishing the reopened queue, revisited two related blocked gate drivers: IR2103STRPBF and IRS2103STRPBF. Manufacturer SOIC diagrams confirm their distinct exact-master symbols, including the inverted LIN input, so these symbols are approved independently. Confirm the IR2103 tape-and-reel suffix and resolve the conservative mould-protrusion courtyard, lands and high-voltage requirements before approving either footprint. See `component_records/INFINEON_IR2103_FAMILY_CAD_EVIDENCE.md`; default official silkscreen is accepted.

Four focused tests covering the two gate drivers and latest LED and RF symbol variants passed. Both gate-driver contact sheets were visually inspected; second exact builds preserved their hashes with `library_current` true. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Continue revisiting blocked groups, including the six remaining related half-bridge drivers. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: all reopened entries reviewed

Live queue: **322 complete, 6 pilot_complete, 62 partial_approved, 14 not_applicable, 0 open and 274 blocked**. Nine outcomes since the 225-outcome checkpoint. The OPSCO SK6812SIDE-A symbol now uses the manufacturer's distinct 1 DIN, 2 VDD, 3 DOUT, 4 GND numbering; the TI CC1020 symbol independently exposes all 32 leads and pad 33 analog ground. Both footprints still require the documented land, fit and assembly evidence. The Jing USB-A, Infineon IR2136 and Intel/Altera EPM1270 remain blocked for the specific manufacturer contact, pin or package evidence recorded in `component_records/JING_901_211A1021D10100_CAD_EVIDENCE.md` and `IR2136_EPM1270_CAD_EVIDENCE.md`. Default official silkscreen is accepted.

Focused tests passed for both newly approved symbols; their contact sheets were visually reviewed and exact rebuilds preserved hashes with `library_current` true. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Revisit blocked groups using updated rules and available evidence. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: Jiangsu Changjing CJ78L05 symbol

Live queue: **322 complete, 6 pilot_complete, 60 partial_approved, 14 not_applicable, 5 open and 271 blocked**. Four outcomes since the 225-outcome checkpoint. Previously browser-reviewed Jiangsu Changjing CJ78L05 SOT-89-3L rev. 2.3 assigns 1 OUT, 2 GND and 3 IN; the matching symbol is approved independently. The cached similarly named JCET sheet is not identity evidence for this manufacturer. Confirm purchasing identity and the tab connection and validate lands and courtyard before footprint approval. See `component_records/JSCJ_CJ78L05_CAD_EVIDENCE.md`; default official silk is accepted.

Four focused tests covering the latest three partial symbols passed. The CJ78L05 contact sheet was visually reviewed; a second exact rebuild preserved the asset hash with `library_current` true. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: WCH CH343G symbol

Live queue: **322 complete, 6 pilot_complete, 59 partial_approved, 14 not_applicable, 6 open and 271 blocked**. Three outcomes since the 225-outcome checkpoint. WCH CH343 manual version 2 page 2 identifies the CH343G SOP-16 pin map. The independently approved symbol represents V3 as passive because the pin is an input or output depending on supply mode, and pin 10 as bidirectional DTR#/TNOW because a pull-down is read at startup. Confirm purchased order code and package tolerances, land fit and courtyard before approving a footprint. See `component_records/WCH_CH343G_CAD_EVIDENCE.md`; default official silk is accepted.

Three focused tests on the latest two partial symbols passed, including a real KiCad netlist export for the ATmega. The CH343G contact sheet was visually reviewed after correcting a label overlap; its second exact rebuild retained the asset hash with `library_current` true. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across 678 entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: Microchip ATmega328P-MU symbol

Live queue: **322 complete, 6 pilot_complete, 58 partial_approved, 14 not_applicable, 7 open and 271 blocked**. Two outcomes since the 225-outcome checkpoint. Microchip DS40001984A identifies the ATmega328P-MU 32M1-A package and pinout. Its official symbol is approved separately; a real KiCad netlist confirms stacked pins 3, 5, 21 and exposed-pad 33 all connect to GND, and pins 4 and 6 to VCC while AVCC stays separate. Confirm the purchased order code and verify the complete footprint, paste, courtyard and grounding before physical approval. See `component_records/MICROCHIP_ATMEGA328P_MU_CAD_EVIDENCE.md`; default official silkscreen is accepted.

Two focused pinout, fallback and KiCad netlist tests passed. The symbol contact sheet was visually reviewed and its second exact rebuild preserved the asset hash with `library_current` true. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` reported **zero consistency errors** across 678 entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: TI TPS60110 symbol

Live queue: **322 complete, 6 pilot_complete, 57 partial_approved, 14 not_applicable, 8 open and 271 blocked**. One outcome since the 225-outcome checkpoint. TI SLVS215C page 2 confirms the exact TPS60110PWPR ordering option and the 20 lead functions. The symbol is approved independently with a visible passive PowerPAD pin 21, which TI says must be soldered and should connect to PGND. Duplicate input, output and ground pins still require the short external connections specified by TI. The footprint, mask, paste and maximum-body courtyard remain under review. See `component_records/TI_TPS60110PWPR_CAD_EVIDENCE.md`; default official silkscreen is accepted.

Six focused tests covering the latest three symbol partials passed. The TPS60110 contact sheet was visually inspected, and a second exact rebuild preserved its asset hash with `library_current` true. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# 225-outcome checkpoint: USB-C, touch and audio

Live queue: **322 complete, 6 pilot_complete, 56 partial_approved, 14 not_applicable, 9 open and 271 blocked**. Twenty-five outcomes since the 200-outcome checkpoint. HRO TYPE-C-31-M-12's 16 signal contacts and separate shield now have a verified symbol-only asset; the manufacturer drawing shows shared power/ground lands, and the footprint, shell slots and board edge still need verification. Toshiba TC7S14FU's symbol is also independently approved. The CY8CMBR3102 and MY1690X-16S remain guarded pending confirmed sourced identities and their documented electrical and package questions. See `component_records/HRO_TYPE_C_31_M_12_CAD_EVIDENCE.md`, `INFINEON_CY8CMBR3102_CAD_EVIDENCE.md`, `MY1690X_16S_CAD_EVIDENCE.md`, and the Toshiba evidence below. Default official silkscreen is accepted.

Four focused symbol and fallback tests passed. Both approved symbols were rendered, visually inspected and rebuilt a second time with unchanged asset hashes and `library_current` true. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: Toshiba TC7S14FU symbol

Live queue: **322 complete, 6 pilot_complete, 55 partial_approved, 14 not_applicable, 12 open and 269 blocked**. Twenty-two outcomes since the 200-outcome checkpoint. Toshiba's product page identifies orderable TC7S14FU,LF; datasheet p. 2 confirms NC, input, ground, inverted output and VCC at pins 1–5. The verified symbol is retained independently without a footprint or project fallback; its datasheet and description now identify Toshiba rather than the electrical family of the KiCad geometry master. The official candidate footprint still requires justified lead fit and a courtyard beyond the maximum body. Default official silkscreen is accepted. Existing 10 × 5 mm catalogue dimensions are unverified SVG defaults, not package dimensions. See `component_records/TOSHIBA_TC7S14FU_CAD_EVIDENCE.md`.

Two focused symbol and fallback tests passed. The symbol was rendered and its contact sheet inspected. Exact regeneration and `library_current` passed; full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: Hongfa relay evidence

Live queue: **322 complete, 6 pilot_complete, 54 partial_approved, 14 not_applicable, 13 open and 269 blocked**. Twenty-one outcomes since the 200-outcome checkpoint. The six-terminal HFD23/012-1ZS bottom-view diagram has two internally joined common contacts; the candidate G5V-1 courtyard leaves essentially no margin along the maximum body, while the alternative Y14 has smaller holes than the manufacturer's recommendation. JZC-33F/012-HS3(555) needs the exact suffix specification and tolerances, as well as confirmed view direction and contact mapping. The G5Q-1A's small dimensional differences from the example are not themselves a rejection. See `component_records/HONGFA_HFD23_JZC33F_CAD_EVIDENCE.md`. Default official silkscreen is accepted.

Both exact guarded manifests regenerated as `needs_review` with no assets and fallback disabled. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: buzzer and inductor evidence

Live queue: **322 complete, 6 pilot_complete, 54 partial_approved, 14 not_applicable, 15 open and 267 blocked**. Nineteen outcomes since the 200-outcome checkpoint. The HYG-9605B drawing confirms opposite polarity-marked contacts but supplies no PCB lands or numeric pin mapping; its data sheet does permit manual soldering at 350 °C within five seconds. The MLT-8530 has a legacy Murata identity conflicting with supplier evidence for Huaneng C94599 and still needs a manufacturer drawing covering polarity and dummy pads. The Taiyo Yuden LBMF1608T100K reference sheet confirms two terminals and toleranced dimensions but not lands; its manufacturer list is empty and the candidate courtyard leaves 0.23 mm at maximum body width. See `component_records/BUZZERS_AND_LBMF1608_CAD_EVIDENCE.md` for evidence and specific remaining tasks. Default official silkscreen is accepted and separate hand-solder footprints are optional.

All three exact guarded manifests were regenerated as `needs_review` with no assets and fallback disabled. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: two regulators and CH340E evidence

Live queue: **322 complete, 6 pilot_complete, 54 partial_approved, 14 not_applicable, 18 open and 264 blocked**. Sixteen outcomes since the 200-outcome checkpoint. Three previously open parts remain guarded after review: the AP2112K-3.3 and RT9080-33 source records lack confirmed orderable identities, and the RT9080N sense variant changes pin 4. The CH340E identity is also unconfirmed, its V3 pin is an external supply input in one operating mode but is typed power output in the installed symbol, and its cached WCH package drawing has nominal dimensions without tolerances. Datasheets, inspected pin maps, example lands, master measurements and specific remaining tasks are recorded in `component_records/AP2112_RT9080_CH340E_CAD_EVIDENCE.md`. Differences from suggested lands alone do not establish incompatibility; default official silkscreen is accepted.

All three exact guarded manifests were regenerated as `needs_review` with no assets and fallback disabled. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: u-blox SAM-M8Q symbol

Live queue: **322 complete, 6 pilot_complete, 54 partial_approved, 14 not_applicable, 21 open and 261 blocked**. Thirteen outcomes since the 200-outcome checkpoint. Manufacturer documentation confirms the SAM-M8Q symbol's 20 pin functions; the independently approved symbol remains unbound to a footprint, with project fallback disabled. The integration manual's land and paste dimensions match the installed footprint, but its courtyard leaves just 0.05 mm beyond the maximum body on each side. Establish assembly clearance and verify physical mapping and paste before footprint approval. Confirm the purchased ordering code and follow the antenna placement requirements. Details: `component_records/UBLOX_SAM_M8Q_CAD_EVIDENCE.md`.

The symbol fields were repositioned and its value shortened to remove overlap; the rendered `parts/electronic_sensor_gnss_module_u_blox_sam_m8q/data/kicad/contact_sheet.png` was visually inspected. Six focused tests passed with one third-party deprecation warning. Exact second regeneration and `library_current` passed; full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: straight header family data correction

Live queue: **322 complete, 6 pilot_complete, 53 partial_approved, 14 not_applicable, 22 open and 261 blocked**. Twelve outcomes since the 200-outcome checkpoint. Four straight 40-position header records have cached family drawings but lack a verified link to the exact purchased variant. The 2 mm records had inherited unrelated 2.54 mm Samtec dimensions and the dual-row records had 80-contact single-row-style lengths. Durable connector population now withholds those unsupported dimensions, and the SVG population guard prevents generic defaults from restoring them. Prior web pages were archived and current metadata warns that existing illustrations are unverified. Confirm the exact variants and mating envelopes, then check physical numbering, finished holes and courtyard against the documented KiCad candidates. Default official silk is accepted. Details: `component_records/BOOMELE_STRAIGHT_HEADER_CAD_EVIDENCE.md`.

Twelve focused header tests passed with one third-party deprecation warning. All four exact guarded manifests were rebuilt with no assets. `library_current` returns false for their `needs_review` status by design; the known `needs_review` shared-packaging issue remains. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 queue entries. Continue open reviews, then revisit blocked groups.

---

# Latest progress: G-Switch and Walsin filter evidence

Live queue: **322 complete, 6 pilot_complete, 53 partial_approved, 14 not_applicable, 26 open and 257 blocked**. Eight outcomes since the 200-outcome checkpoint. The G-Switch GT-TC026 family drawing confirms surface-mount construction and paired physical contacts, but the legacy ID omits the exact force and height suffix. Identify the purchased variant and verify compatible lands, pad numbering and actuator clearance. The Walsin RFCMF1220100M4T catalogue identifies the exact USB common-mode filter and maximum 2.40 x 1.60 mm body, but does not specify numbered terminals or PCB lands. The installed candidate courtyard leaves only 0.05 mm at each side of that maximum width before placement tolerance. Obtain endpoint and land evidence, establish pad mapping and adequate courtyard. Both guarded manifests remain asset-free with fallback disabled; default official silk is accepted. Details: `component_records/G_SWITCH_GT_TC026_CAD_EVIDENCE.md` and `component_records/WALSIN_RFCMF1220100M4T_CAD_EVIDENCE.md`.

Seven focused four-terminal-switch tests passed with one third-party deprecation warning. Exact guarded rebuilds passed; full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 queue entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: Switronic IT-1109S physical-contact symbol

Live queue: **322 complete, 6 pilot_complete, 53 partial_approved, 14 not_applicable, 28 open and 255 blocked**. Six outcomes since the 200-outcome checkpoint. The exact Switronic IT-1109S has a hashed symbol-only partial approval against its manufacturer drawing, which identifies physical terminals 1/2 as one switch side and 3/4 as the other. It reuses the guarded four-terminal transformation established for the Alps SKRPACE010. KiCad CLI netlist exports independently confirm the physical pin pairing for both parts. No installed switch footprint exactly matches the IT-1109S drawing's nominal land coordinates; compatible land geometry, physical pad numbering, tolerances and maximum-body courtyard evidence remain necessary. Default official silk is accepted; fallback remains disabled. See `component_records/SWITRONIC_IT1109S_CAD_EVIDENCE.md` and the inspected `parts/electronic_switch_tactile_surface_mount_switronic_it_1109s/data/kicad/contact_sheet.png`.

Ten focused switch and CCS811 tests passed with one third-party deprecation warning. Exact regeneration and `library_current` passed; full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 queue entries. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: Alps SKRPACE010 physical-contact symbol

Live queue: **322 complete, 6 pilot_complete, 52 partial_approved, 14 not_applicable, 29 open and 255 blocked**. Five outcomes since the 200-outcome checkpoint. The exact Alps Alpine SKRPACE010 has a hashed symbol-only partial approval. The guarded switch transformation stacks physical terminals 1/2 on one side and 3/4 on the other; KiCad CLI netlist export confirms both physical pins appear on the correct electrical net. The candidate footprint has repeated 1/1 and 2/2 numbering and cannot be bound directly. Obtain formal assembly tolerances, physical pad mapping and maximum-body courtyard evidence before footprint approval. Default official silk is accepted; fallback remains disabled. See `component_records/ALPS_SKRPACE010_CAD_EVIDENCE.md` and the inspected `parts/electronic_switch_tactile_surface_mount_alps_alpine_skrpace010/data/kicad/contact_sheet.png`.

Seven focused switch and CCS811 tests passed with one third-party deprecation warning. Exact second regeneration and `library_current` passed; full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors**. The Switronic IT-1109S manufacturer drawing independently shows the same four-terminal electrical pairing; investigate reuse while keeping its own footprint evidence separate. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: ams CCS811B symbol

Live queue: **322 complete, 6 pilot_complete, 51 partial_approved, 14 not_applicable, 30 open and 255 blocked**. Four outcomes since the 200-outcome checkpoint. The exact ams CCS811B-JOPR has a hashed symbol-only partial approval against the manufacturer's ten terminals and exposed ground pad, conventionally numbered 11. Pins 4 PWM and 5 Sense must be joined; pad 11 must be grounded. The legacy LGA-20 ID is incorrect and is retained for compatibility, while the generated symbol displays the exact part number. Confirm purchasing identity and establish exposed-pad paste coverage and maximum-body courtyard before footprint approval. Default silk is accepted; fallback remains disabled. See `component_records/AMS_CCS811B_CAD_EVIDENCE.md` and the visually inspected `parts/electronic_sensor_air_quality_lga_20_ams_ccs811b_jopr/data/kicad/contact_sheet.png`.

Six focused CCS811 and TCRT5000L tests passed with one third-party deprecation warning. Exact second regeneration and `library_current` passed; full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors**. The Alps SKRPACE010 manufacturer catalog circuit was rechecked: physical terminals 1 and 2 are joined, as are 3 and 4, and their mapping to any two-net symbol and repeated footprint pads must be explicit. Continue the open reviews, then revisit blocked groups; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: BOOMELE XH family

Live queue: **322 complete, 6 pilot_complete, 50 partial_approved, 14 not_applicable, 31 open and 255 blocked**. Three outcomes since the 200-outcome checkpoint. The XH-3A, XH-5A and XH-6A cached manufacturer drawing was visually rechecked: it specifies 1.0 +0.1/-0 mm board holes and does not identify contact one relative to the latch. The related official KiCad JST master uses 0.95 mm drills. Establish numbering and demonstrate finished-hole and mating compatibility before approval; default official silkscreen is accepted. Existing recheck guards remain in place and manifests have no approved assets. Queue evidence has the exact part-specific dimensions and remaining work.

Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors**. Continue open reviews and revisit blocked families. Preserve the known `needs_review` shared-packaging issue.

---

# 200-outcome checkpoint: optical sensor and identity blockers

Live queue: **322 complete, 6 pilot_complete, 50 partial_approved, 14 not_applicable, 34 open and 252 blocked**. This is 25 outcomes since the 175-outcome checkpoint. Vishay TCRT5000L has a manufacturer-evidenced, hashed symbol-only partial approval; its OOMP/KiCad pin numbering is a documented convention because the manufacturer drawing names terminal functions by position. Confirm the purchased part and obtain lead-placement and finished-hole evidence before footprint approval. The inspected preview is `parts/electronic_sensor_tcrt5000_4_pin_vishay_tcrt5000l/data/kicad/contact_sheet.png`; details are in `component_records/VISHAY_TCRT5000L_CAD_EVIDENCE.md`. The SL2.1A symbol preview is `parts/electronic_ic_controller_usb_hub_controller_4_port_sop_16_corechips_sl21a/data/kicad/contact_sheet.png`.

Two generic microSD sockets lack manufacturer, exact order code, switch configuration and pad geometry. Their unverified symbol leads were archived under `tmp/terra_cad/micro_sd_unverified_archive/`, exact recheck decisions disable fallback, and their rebuilt manifests contain no approved assets. The onsemi MMBT4403 legacy identifier lacks an orderable suffix; the manufacturer document for the related L variants is not proof of exact identity. These three reviews remain blocked pending specific identity and fit evidence. Default official silkscreen is accepted.

Focused optical-sensor, SL2.1A and microSD guard tests passed; exact regeneration and `library_current` were checked for changed generated assets. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** across all 678 queue entries. Continue the open reviews, then revisit blocked families. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: CoreChips SL2.1A hub symbol

Live queue: **322 complete, 6 pilot_complete, 49 partial_approved, 14 not_applicable, 38 open and 249 blocked**. Twenty-one outcomes since the 175-outcome checkpoint. The SL2.1A has a hashed symbol-only partial approval. Its guarded KiCad-master transformation reconstructs the manufacturer SOP-16 hub pinout, with USB data pairs, oscillator and internal-regulator pins identified. CoreChips attribution follows the source ID and matching datasheet; validate the actual purchased device. Obtain lead-position or compatible land-pattern evidence and a maximum-body courtyard before footprint release. Default silk is accepted; fallback remains disabled. See `component_records/CORECHIPS_SL21A_CAD_EVIDENCE.md`.

The contact sheet at `parts/electronic_ic_controller_usb_hub_controller_4_port_sop_16_corechips_sl21a/data/kicad/contact_sheet.png` was visually inspected. Five focused SL2.1A and UTC tests passed with one third-party warning. Exact second regeneration and `library_current` passed; full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors**. Continue open reviews, then revisit blocked groups; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: UTC 78L05G regulator symbol

Live queue: **322 complete, 6 pilot_complete, 48 partial_approved, 14 not_applicable, 39 open and 249 blocked**. Twenty outcomes since the 175-outcome checkpoint. UTC 78L05G-AB3-R has a hashed symbol-only partial approval: its output/ground/input pins were checked against the exact ordering variant, which differs from -AB3-C-R. Obtain the UTC package drawing, compatible land geometry, and tab-to-pin connection before approving a footprint. Default silk is accepted; fallback remains disabled. See `component_records/UTC_78L05G_AB3_R_CAD_EVIDENCE.md`.

The contact sheet at `parts/electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_89_3_utc_unisonic_tech_78l05g_ab3_r/data/kicad/contact_sheet.png` was visually inspected. Five focused UTC and AP4435GM tests passed with one third-party warning. Exact second regeneration and `library_current` passed; full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors**. The open CJ78L05 row now flags that the cached PDF names Jiangsu Changjiang while the catalogue names Jiangsu Changjing; establish exact source attribution before relying on it. Continue open reviews, then revisit blocked groups; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: AP4435GM MOSFET symbol

Live queue: **322 complete, 6 pilot_complete, 47 partial_approved, 14 not_applicable, 40 open and 249 blocked**. Nineteen outcomes since the 175-outcome checkpoint. APEC AP4435GM has a hashed, symbol-only partial approval using the matching P-channel FDS9435A KiCad master, with corrected device metadata and nominal body dimensions. Manufacturer package and polarity were checked; KiCad CLI netlist export confirms stacked source pins 1–3 and drain pins 5–8 connect correctly. Lead-position limits, maximum mould protrusions and a maximum-body courtyard remain to be established before footprint release. Default silk is accepted; fallback remains disabled. See `component_records/APEC_AP4435GM_SO8_CAD_EVIDENCE.md`.

The contact sheet at `parts/electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_30_volt_9_amp_apec_advanced_power_elec_ap4435gm/data/kicad/contact_sheet.png` was visually inspected. Forty-three focused tests and 538 subtests passed with one third-party warning. A second exact regeneration and `library_current` passed; full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors**. Continue open reviews, then revisit blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: IR2520D ballast-controller symbol

Live queue: **322 complete, 6 pilot_complete, 46 partial_approved, 14 not_applicable, 41 open and 249 blocked**. Eighteen outcomes since the 175-outcome checkpoint. Infineon IR2520DPbF now has a hashed symbol-only partial approval. The guarded IR2153 transformation renumbers and relabels the oscillator and common pins to match the IR2520D manufacturer diagram; its FMIN and VCO electrical types remain passive because of their external component networks and active charge/discharge behavior. Midpoint PDIP body dimensions replace the generic placeholder. Formed-lead, finished-hole, maximum-body courtyard and application-specific high-voltage clearance evidence remain necessary for a footprint. Default silk is accepted. See `component_records/INFINEON_IR2520D_PDIP_CAD_EVIDENCE.md`; fallback remains disabled.

Six focused IR2520D and AT25 tests passed. The contact sheet at `parts/electronic_ic_driver_fluorescent_ballast_controller_dip_8_infineon_ir2520dpbf/data/kicad/contact_sheet.png` was visually inspected. Second exact regeneration and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors**. Continue open reviews, then revisit blocked groups; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: AT25DF321A flash symbol

Live queue: **322 complete, 6 pilot_complete, 45 partial_approved, 14 not_applicable, 42 open and 249 blocked**. Seventeen outcomes since the 175-outcome checkpoint. Renesas AT25DF321A-SH-T has a hashed symbol-only partial approval. The pinout is based on manufacturer 3686C; dual-mode SI/SIO and SO/SOI are bidirectional, while WP and HOLD are inputs, not quad-I/O pins. A guarded transformation adapts the KiCad AT25SF081 master and checks its complete original pin signature. Body dimensions now use the 8S2 midpoint instead of a placeholder. For footprint release obtain lead-position/assembly evidence and a maximum extent for the drawing's excluded resin burrs; default silk is accepted. See `component_records/RENESAS_AT25DF321A_CAD_EVIDENCE.md`. Fallback remains disabled.

Five focused AT25 and Murata tests passed. The corrected contact sheet at `parts/electronic_ic_memory_spi_nor_flash_32_mbit_soic_8_208mil_renesas_at25df321a_sh_t/data/kicad/contact_sheet.png` was visually inspected. Second exact regeneration and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors**. Continue open reviews, then revisit blocked groups; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: Murata CSTLS resonator symbol

Live queue: **322 complete, 6 pilot_complete, 44 partial_approved, 14 not_applicable, 43 open and 249 blocked**. Sixteen outcomes since the 175-outcome checkpoint. Murata CSTLS4M00G53-B0 has a hashed, visually inspected symbol-only approval: pins 1 and 3 are resonator ends and pin 2 is the common connection to the internal capacitors. The source now records the manufacturer's nominal 8 x 3 mm family body instead of the 10 x 5 mm generic placeholder. The catalogue expressly describes typical specifications and directs users to the exact approval sheet. Obtain that sheet, provide a courtyard enclosing the maximum body plus margin, and check finished-hole fit before approving a footprint. Default silk overlap is accepted and is not the blocker. See `component_records/MURATA_CSTLS4M00G53_CAD_EVIDENCE.md`; fallback remains disabled.

Two focused tests passed. The symbol contact sheet at `parts/electronic_crystal_sip_3_2_5mm_through_hole_ceramic_resonator_4_mhz_15_pf_30_ohm_esr_murata_electronics_cstls4m00g53_b0/data/kicad/contact_sheet.png` was visually inspected. Exact second generation and `library_current` passed. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` reported **zero consistency errors** before the identical second regeneration. Continue open reviews, then investigate revisitable blocked groups; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: IR2110, IR2112 and IR2113 symbols

Live queue: **322 complete, 6 pilot_complete, 43 partial_approved, 14 not_applicable, 44 open and 249 blocked**. Fifteen outcomes since the 175-outcome checkpoint. Three Infineon SOIC-16W gate drivers now have hashed symbol-only partial approvals: IR2110STRPBF, IR2112SPBF and IR2113STRPBF. Manufacturer SOIC pin assignments and signal types were checked, unspecified positions are left unconnected, and body dimensions were corrected from 9.9 x 3.9 mm to 10.3 x 7.5 mm midpoint dimensions. `component_records/INFINEON_IR211X_SO16W_CAD_EVIDENCE.md` describes the shared family evidence and the unresolved land geometry: the official 0.60 mm pad width needs a lead-position/GD&T and assembly compatibility justification, and the courtyard must enclose the maximum body plus mold protrusions. High-voltage board clearance is application-specific. No footprints are approved; fallback remains disabled.

The IR2110 and IR2112 contact sheets at `parts/electronic_ic_driver_half_bridge_gate_driver_soic_16_infineon_ir2110strpbf/data/kicad/contact_sheet.png` and `parts/electronic_ic_driver_half_bridge_gate_driver_soic_16_infineon_ir2112spbf/data/kicad/contact_sheet.png` were visually inspected. Ten focused IR211x and BL1117 tests passed with one third-party warning. Second exact regeneration and `library_current` passed for all three. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` reported **zero consistency errors** before the identical second regenerations. Continue open reviews, then investigate revisitable blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: BL1117 independent symbol and footprints

Live queue: **322 complete, 6 pilot_complete, 40 partial_approved, 14 not_applicable, 47 open and 249 blocked**. Twelve outcomes since the 175-outcome checkpoint. BL1117-33CX now has its manufacturer-verified three-pin symbol alongside its two existing footprint assets; the pre-existing footprint source and generated hashes were verified unchanged. These are **independent partial approvals, not an approved combined set**: manufacturer tab-to-output connectivity remains unconfirmed and the courtyard needs maximum-body clearance. The generated symbol has an empty footprint association, fallback is disabled, and the manifest prominently states the unresolved compatibility blocker. See `component_records/SHANGHAI_BELLING_BL1117_CAD_EVIDENCE.md`. The preview at `parts/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_shanghai_belling_bl1117_33cx/data/kicad/contact_sheet.png` was inspected. Exact second regeneration and `library_current` passed.

Partial approval now supports independently hashed symbol and footprint assets only with a mandatory compatibility reason. The generated symbol does not bind to the footprint; a changed reason invalidates `library_current`. Sixteen related tests passed and the added mandatory-reason test passed, with one third-party warning. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** after the final validation change. Continue open reviews and revisit blocked families; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: AT89C2051 symbol and HEF4014 investigation

Live queue: **322 complete, 6 pilot_complete, 39 partial_approved, 14 not_applicable, 48 open and 249 blocked**. Eleven outcomes since the 175-outcome checkpoint. Exact Microchip AT89C2051-24PU is now a hashed symbol-only partial approval: the manufacturer's 20-pin mapping and electrical types were checked, and the generated contact sheet was visually inspected at `parts/electronic_ic_microcontroller_8_bit_8051_dip_20_microchip_at89c2051_24pu/data/kicad/contact_sheet.png`. The manufacturer drawing shows the existing DIP-20 courtyard is shorter than the maximum body. Obtain formed-lead placement and finished-hole evidence and provide a maximum-body-plus-flash courtyard before approving a footprint. Evidence is in `component_records/MICROCHIP_AT89C2051_PDIP_CAD_EVIDENCE.md`; fallback remains disabled. A second exact regeneration and `library_current` passed. Seven focused AT89C2051 and VIPer tests passed with one third-party warning.

HEF4014BT remains blocked pending confirmation of its exact ordering suffix. The manufacturer's 4014 register has synchronous loading; pin-compatible 4021 has asynchronous loading and needs a corrected symbol. Its SOT109-1 courtyard can be reused once identity is established. No CAD was released for it. The full `python -B -X utf8 -m kicad_agents.cad_review --verify` reported **zero consistency errors**. Continue open reviews, then investigate revisitable blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: Nexperia HEF4014 identity investigation

Live queue: **322 complete, 6 pilot_complete, 38 partial_approved, 14 not_applicable, 49 open and 249 blocked**. Ten outcomes since the 175-outcome checkpoint. HEF4014BT is blocked pending confirmation of its exact ordering suffix: the source gives an unsuffixed name and Nexperia lists HEF4014BT,653 as an example, but equivalence is not established. Philips documents a synchronous positive-edge register; pin-compatible 4021 has asynchronous loading and requires a functionally corrected symbol. The SOT109-1 family courtyard can be reused when identity is confirmed. No CAD was released and fallback remains disabled. See the queue row and existing HEF4014 evidence records.

Continue open reviews, then investigate revisitable blocked groups. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: TI SN74CB3Q3257 multiplexer

Live queue: **322 complete, 6 pilot_complete, 38 partial_approved, 14 not_applicable, 50 open and 248 blocked**. Nine outcomes since the 175-outcome checkpoint. TI SN74CB3Q3257DBQR is complete: exact DBQ orderable, all four switch channels, controls, power and 16 pads were checked against TI SCDS135F. The official compatible lands are retained and the courtyard is expanded for the maximum body plus end protrusions and 0.25 mm margin. The nominal body dimensions now reflect TI rather than the legacy taxonomy. The long symbol value was moved clear after inspecting the first preview; the regenerated contact sheet was inspected at `parts/electronic_ic_logic_quad_2_channel_fet_multiplexer_ssop_16_4_4mm_texas_instruments_sn74cb3q3257dbqr/data/kicad/contact_sheet.png`. Evidence: `component_records/TI_SN74CB3Q3257_DBQ_CAD_EVIDENCE.md`.

Six focused TI bus-switch tests passed with one third-party warning. Exact regeneration and `library_current` passed with fallback disabled. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned zero consistency errors after the field correction. Continue open reviews, then revisit blocked families; physical sign-off remains separate. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: Vishay MOSFET and Holtek regulator symbols

Live queue: **321 complete, 6 pilot_complete, 38 partial_approved, 14 not_applicable, 51 open and 248 blocked**. Eight outcomes since the 175-outcome checkpoint. Vishay IRFL9014TRPbF and Holtek HT7533-1 now have independently verified, hashed symbol-only partial approvals. Both contact sheets were rendered and visually inspected. The Vishay footprint needs an applicable maximum outline including mould flash; the Holtek footprint needs authoritative evidence of the exposed tab's electrical connection and compatible assembly geometry. See `component_records/VISHAY_IRFL9014_SOT223_CAD_EVIDENCE.md` and `component_records/HOLTEK_HT7533_SOT89_CAD_EVIDENCE.md`. Fallback is disabled and neither footprint is approved.

Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors**. The recent ADE7953 and ATmega focused suite passed four tests with one third-party warning. Continue the open reviews and then revisit blocked families; physical sign-off is separate. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: ATmega TQFP and ADE7953

Live queue: **321 complete, 6 pilot_complete, 36 partial_approved, 14 not_applicable, 53 open and 248 blocked**. Six outcomes since the 175-outcome checkpoint. ATmega16A-AU, ATmega32A-AU and ATmega128A-AU are complete: exact manufacturer pinouts and compatible 44A/64A TQFP lands were verified, with courtyard corners expanded for maximum body and protrusion. The ATmega16A and ATmega128A contact sheets in their `data/kicad/contact_sheet.png` files were visually inspected. See `component_records/MICROCHIP_ATMEGA_TQFP_CAD_EVIDENCE.md`.

ADI ADE7953ACPZ has a hashed symbol-only partial approval with manufacturer pin functions checked and corrected. Its candidate LFCSP footprint needs better evidence for the full lead and position tolerances before approval. See `component_records/ADI_ADE7953ACPZ_CAD_EVIDENCE.md`. The two ST VIPer DIP partials below account for the other outcomes.

Focused ADE7953 and ATmega tests passed (4 tests, one third-party warning); full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned zero consistency errors. Continue open reviews, then investigate blocked families. Physical sign-off remains separate. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: ST VIPer DIP symbol subsets

Live queue: **318 complete, 6 pilot_complete, 35 partial_approved, 14 not_applicable, 57 open and 248 blocked**. Two further open reviews received partial outcomes since the 175-outcome checkpoint. ST VIPer12ADIP-E and VIPer22ADIP-E share the verified DIP-8 numbered pinout and functional representation in `Regulator_Switching:VIPer22ADIP-E`. Their symbols are approved without footprints; the footprint guard requires evidence for formed-lead placement and finished-hole fit, body/courtyard and application-specific high-voltage clearances. See `component_records/ST_VIPER_DIP8_CAD_EVIDENCE.md`. Generated symbol links point to the appropriate ST product and their footprint properties are empty. The VIPer12 contact sheet was inspected at `parts/electronic_ic_power_management_offline_switching_converter_dip_8_stmicroelectronics_viper12adipe/data/kicad/contact_sheet.png`.

Both focused tests passed, and full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors**. Physical sign-off remains separate. Continue open reviews and investigate blocked families; preserve the known `needs_review` shared-packaging issue.

---

# 175-outcome checkpoint: power devices and supervisor

Live queue: **318 complete, 6 pilot_complete, 33 partial_approved, 14 not_applicable, 59 open and 248 blocked**. Since the 150-outcome checkpoint, 25 open reviews received outcomes: 19 complete, three partial and three blocked. The current queue remains authoritative. Physical sign-off is separate.

The latest completed parts are ST UC3845BD1013TR, Richtek RT9742CGJ5, Microchip TC7660EOA713, Microchip ATtiny404-SSNR and ATtiny1604-SSNR, TI ADS1219IPW and onsemi 74VHCT244AMTCX. Their exact identities, manufacturer pinouts and compatible lands are recorded in their component evidence files. Richtek's nominal 0.95 mm pitch admits a 0.838 mm minimum, so its 0.80 mm-wide derived lands account for lead and pitch tolerances and leave 0.15 mm copper clearance; fabricator rules still apply. TC7660 capacitor pins were corrected to passive, and long TC7660 symbol labels were separated after preview inspection. Both exact regeneration and `library_current` passed with fallback disabled. TI PCA9554PW remains blocked because its catalogue ID does not establish a full orderable suffix.

MaxLinear SP706SEN-L/TR now retains a hashed symbol-only partial approval: its SOIC watchdog, power-fail and active-low reset pins are checked and MR is an input. Exar's drawing gives basic NSOIC body dimensions without tolerance limits, so obtain MS-012 variation AA limits or an equivalent manufacturer drawing before approving a footprint. Its preview was inspected after separating its labels. Representative contact sheets: `parts/electronic_ic_power_management_processor_supervisor_watchdog_soic_8_maxlinear_sp706sen_l_tr/data/kicad/contact_sheet.png`, `parts/electronic_ic_power_management_high_side_power_switch_with_flag_tsot_23_5_richtek_rt9742cgj5/data/kicad/contact_sheet.png`, and `parts/electronic_ic_power_management_current_mode_pwm_controller_soic_8_stmicroelectronics_uc3845bd1013tr/data/kicad/contact_sheet.png`.

The latest focused power-device suite passed **9 tests**, with one third-party deprecation warning. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors** after the final symbol and hash update. Continue open reviews and revisit blocked families. Preserve the known `needs_review` shared-packaging issue; do not rebuild shared packages.

---

# Latest progress: Nexperia dual-supply 164245

Live queue: **311 complete, 6 pilot_complete, 32 partial_approved, 14 not_applicable, 69 open and 246 blocked**. Fifteen outcomes since the 150-outcome checkpoint. Nexperia 74ALVC164245DGG:11 exact identity, 48 numbered pins and compatible SOT362-1 lands are documented in `component_records/NEXPERIA_164245_EVIDENCE.md`. The guarded symbol separates VCC(A) pins 31/42 from VCC(B) pins 7/18; each same-rail pair remains stacked. Bidirectional bus pins and active-low enables were checked. The generated preview `tmp/terra_cad/nexperia_164245_preview/symbol.png` was inspected after moving the supply labels clear of controls. Exact population, regeneration, independent rebuild and `library_current` passed with fallback disabled. Twelve related regression tests passed with one third-party warning. Full `cad_review --verify` returned **zero consistency errors** after the final metadata correction; physical sign-off remains separate. Continue open reviews and revisit blocked families; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: onsemi LCX16244 partial symbol

Live queue: **310 complete, 6 pilot_complete, 32 partial_approved, 14 not_applicable, 70 open and 246 blocked**. Fourteen outcomes since the 150-outcome checkpoint. onsemi 74LCX16244MTDX exact identity and all 48 numbered pins are verified; `component_records/ONSEMI_LCX16374_TSSOP48_EVIDENCE.md` records the case 948BQ drawing and unresolved mould-flash maximum. The guarded four-bank buffer symbol is approved alone with hashed master and generated asset, correct global I/O labels, tri-state outputs and four active-low enables; no footprint approved and fallback disabled. Exact regeneration, independent fresh rebuild and `library_current` passed; generated preview `tmp/terra_cad/onsemi_lcx16244_preview/symbol.png` was visually inspected. Ten focused onsemi/Nexperia tests passed with one third-party warning. Full `cad_review --verify` returned **zero consistency errors**; physical sign-off remains separate. Continue open reviews and revisit blocked families; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: onsemi LCX16374 flip-flop

Live queue: **310 complete, 6 pilot_complete, 31 partial_approved, 14 not_applicable, 71 open and 246 blocked**. Thirteen outcomes since the 150-outcome checkpoint. Exact 74LCX16374MTDX, all 48 numbered pins and case 1201-01 manufacturer lands are recorded in `component_records/ONSEMI_LCX16374_TSSOP48_EVIDENCE.md`; onsemi lists this orderable discontinued. Guarded symbol uses global I/O labels and positive-edge clocks; guarded footprint uses 1.00 × 0.32 mm recommended lands and a courtyard with flash and geometric allowances. The generated symbol preview `tmp/terra_cad/onsemi_lcx16374_preview/symbol.png` was visually inspected. Exact regeneration and `library_current` passed with fallback disabled. Eight focused onsemi/Nexperia tests passed, one third-party warning. Full `cad_review --verify` reported **zero consistency errors**; physical sign-off remains separate. The related 74LCX16244MTDX case 948BQ drawing omits a flash limit and remains open for further evidence. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: three Nexperia SOT362-1 logic devices

Live queue: **309 complete, 6 pilot_complete, 31 partial_approved, 14 not_applicable, 72 open and 246 blocked**. Twelve outcomes since the 150-outcome checkpoint. Exact 74LVC16244ADGG,118, 74LVC162245ADGG:11 and 74LVC16374ADGG,118 identity, all pins, zero-based bus labels and SOT362-1 compatible land geometry are recorded in `component_records/NEXPERIA_SOT362_LOGIC_EVIDENCE.md`. Guarded symbols and compatible DGG48 lands regenerate for only the reviewed orderables. The transceiver symbol preview `tmp/terra_cad/nexperia_sot362_preview/symbol.png` was inspected. Independent rebuilds and altered-master rejection passed; focused Nexperia and prior-family regression tests: **15 passed**, one external pytest warning. Full `cad_review --verify` returned **zero consistency errors**. Continue open reviews and revisit blocked families; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: DGG48 storage devices

Live queue: **306 complete, 6 pilot_complete, 31 partial_approved, 14 not_applicable, 75 open and 246 blocked**. Nine outcomes since the 150-outcome checkpoint. TI SN74ALVCH16374DGGR is a positive-edge two-bank D flip-flop; TI SN74LVTH16373DGGR is a two-bank transparent latch. Both exact DGG orderables, numbered pins, active-low enables, bus-hold data inputs and manufacturer example lands are documented in `component_records/TI_SN74X1637X_DGG_EVIDENCE.md`. Guarded derived symbols retain clock triangles only for the flip-flop and plain level enables for the latch. Generated previews `tmp/terra_cad/sn74x1637x_preview/flipflop.png` and `latch.png` were visually inspected. The reviewed 1.50 × 0.30 mm DGG48 lands and ±4.75 × ±6.70 mm courtyard are reused; default silk is accepted and optional hand footprints omitted. Exact regeneration, independent fresh rebuild and `library_current` passed with fallback disabled. Nine focused storage/buffer/transceiver regression tests passed, one external pytest warning. Full `cad_review --verify` returned **zero consistency errors**; physical sign-off remains separate. Continue open reviews and revisit blocked families; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: two DGG48 buffers and one identity blocker

Live queue: **304 complete, 6 pilot_complete, 31 partial_approved, 14 not_applicable, 77 open and 246 blocked**. Seven outcomes since the 150-outcome checkpoint. TI SN74ABT162244DGGR and SN74LVTH162244DGGR exact orderables, pinouts, and DGG0048A example lands are documented in `component_records/TI_SN74X162244_DGG_EVIDENCE.md`. The latter has bus-hold inputs. Guarded symbols show four independently enabled non-inverting buffer banks with tri-state outputs; generated ABT symbol preview `tmp/terra_cad/sn74x162244_preview/symbol.png` was visually inspected. Both use the reviewed DGG48 land pattern and maximum-body-plus-flash courtyard, with default silk accepted and optional hand footprint omitted. Exact regeneration, independent fresh rebuild, and `library_current` passed with fallback disabled; six focused buffer/transceiver regression tests passed, with one external pytest warning. ALVC16244 catalogue orderable SN74ALVC16244ADGGRG4 is blocked because TI lists 74ALVC16244ADGGRG4 and SN74ALVC16244ADGGR, not the exact combined code; additionally the catalogue body size conflicts with TI. Confirm exact identity before releasing CAD. Full `cad_review --verify` after recording the additional blocker returned zero consistency errors. Preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: SN74LVCH16245ADGGR completed

Live queue: **302 complete, 6 pilot_complete, 31 partial_approved, 14 not_applicable, 80 open and 245 blocked**. Four outcomes since the 150-outcome checkpoint. TI SCES495C identifies the exact DGG orderable and all 48 pins; DGG0048A drawing supplies the manufacturer example lands and maximum body and flash. Evidence: `component_records/TI_SN74LVCH16245A_DGG_EVIDENCE.md`. The guarded transceiver symbol uses TI bank labels and active-low enables; the guarded 48-pin footprint has 1.50 × 0.30 mm lands, 0.50 mm pitch, 7.50 mm row spacing and a ±4.75 × ±6.70 mm courtyard. Default silk accepted; optional hand footprint omitted. The package transformation is guarded to this exact part until each additional identity and pinout is reviewed. Exact regeneration, independent temporary rebuild and `library_current` passed with fallback disabled. Six focused SN74LVCH16245A/SP3223E tests passed with one external pytest warning. Full `cad_review --verify`: **zero consistency errors**; physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: SP3243E symbol preserved

Live queue: **301 complete, 6 pilot_complete, 31 partial_approved, 14 not_applicable, 81 open and 245 blocked**. Three outcomes since the 150-outcome checkpoint. Sipex SP3243E pp. 7 and 11 establish all 28 pin functions and the always-active complementary R2OUT on pin 20; exact distributor SP3243EEA-L/TR identity is recorded in `component_records/JLC_C6853.yaml`. The guarded 595-derived symbol is approved alone; obtain the current exact-orderable manufacturer package drawing before approving a footprint. Existing `component_records/DISPLAY_RENDER_MAXLINEAR_SP3243E_SSOP28_RESEARCH.md` records the evidence and potential reusable land pattern. Generated symbol preview `tmp/terra_cad/sp3243_preview/` was visually inspected. Exact regeneration, independent temporary rebuild and `library_current` passed with fallback disabled. Nine focused SP3243E/ADM213E/SP3223E tests passed, one external pytest warning. Full `cad_review --verify`: **zero consistency errors**; physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: ADM213EARSZ-REEL completed

Live queue: **301 complete, 6 pilot_complete, 30 partial_approved, 14 not_applicable, 82 open and 245 blocked**. Two outcomes since the 150-outcome checkpoint. ADI Rev E pp. 3, 7, 18 and 20 establish exact ADM213EARSZ-REEL identity, RS-28 outline and all 28 pin functions; EN is active high, SHDN active low, and receiver outputs 4–5 remain active in shutdown when EN is high. Guarded symbol and the matching-lead Exar-compatible SSOP land pattern are recorded in `component_records/DISPLAY_RENDER_ADI_ADM213E_SSOP28_EVIDENCE.md`. The footprint uses 2.25 × 0.43 mm lands and a ±4.65 × ±5.50 mm maximum-body courtyard. The generated symbol and footprint previews in `tmp/terra_cad/adm213_preview/` and `tmp/terra_cad/adm213_fp_preview/` were visually inspected. The default silk is accepted and the separate hand footprint is optional. Exact regeneration, independent fresh rebuild and `library_current` passed with fallback disabled. Six focused ADM213E/SP3223E tests passed, with one external pytest warning. Full `cad_review --verify`: **zero consistency errors**; physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known `needs_review` shared-packaging issue.

---

# Latest progress: SP3223EEA-L/TR completed

Live queue: **300 complete, 6 pilot_complete, 30 partial_approved, 14 not_applicable, 83 open and 245 blocked**. One outcome since the 150-outcome checkpoint. Exar's exact SP3223EEA-L/TR SSOP20 orderable, pin table and corrected pin 9 R2IN are established in `component_records/DISPLAY_RENDER_MAXLINEAR_SP3223E_SSOP20_RESEARCH.md` and `tmp/terra_cad/sheets/j389.pdf` pp8,18–20. The generated, guarded symbol has all 20 functions, overbarred controls and tri-state outputs; its preview `tmp/terra_cad/sp3223_preview/symbol.png` was visually inspected. The guarded SSOP20 footprint follows Exar's 2.25 × 0.43 mm lands, 0.65 mm pitch, 4.30 mm inner gap and 8.80 mm outer span, with ±4.65 × ±4.00 mm courtyard around maximum body and lands. Default KiCad silk accepted; no separate hand footprint. Targeted regeneration, an independent temporary rebuild and `library_current` passed with fallback disabled. Seven focused regression tests passed before the additional rebuild test; all three SP3223-specific tests passed afterward, with one external pytest warning. Full-queue `cad_review --verify`: **zero consistency errors**; physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known `needs_review` shared-packaging issue.

---

# 150-outcome checkpoint: RS-232 and RS-485 partial symbols

Live queue: **299 complete, 6 pilot_complete, 30 partial_approved, 14 not_applicable, 84 open and 245 blocked**. Twenty-five additional outcomes since the 125-outcome checkpoint. The SP232EEN-L/TR and SP3485EN-L/TR now retain verified, regenerated symbol-only partial CAD, with exact numbered pins, electrical types and disabled fallback. Their Exar package drawings identify JEDEC MS-012 variations AC and AA respectively but give D, E1 and E as basic without their tolerances; obtain applicable standard or manufacturer tolerances before checking the lands and courtyard. No footprints approved for either part. Durable evidence is in `component_records/DISPLAY_RENDER_MAXLINEAR_RS232_SO16_EVIDENCE.md` and `component_records/DISPLAY_RENDER_MAXLINEAR_RS485_SOIC8_EVIDENCE.md`. The SP232E generated symbol preview was inspected at `tmp/terra_cad/sp232_preview/symbol.png`; representative full symbol previews from the batch include `tmp/terra_cad/sja1000_preview/symbol.png` and `tmp/terra_cad/cy2308_preview/symbol.png`.

Exact-part regeneration and `library_current` passed. The focused partial-symbol tests passed **3 tests**; the preceding decision and SJA1000 suite passed **94 tests**, each with one external pytest warning. Full `python -B -X utf8 -m kicad_agents.cad_review --verify` returned **zero consistency errors**; physical sign-off remains separate. Continue open reviews and revisit blocked families. Preserve the known `needs_review` shared-packaging issue; do not rebuild shared packages.

---

# Latest progress: NXP SJA1000 completed

Live queue: **299 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 86 open and 245 blocked**. Twenty-three outcomes since the 125-outcome checkpoint. Completed exact SJA1000T/N1,118: NXP product table and datasheet pp3,5–6,64 establish orderable identity, SOT136-1 package and 28 pins; detailed evidence is in `component_records/DISPLAY_RENDER_NXP_SJA1000_SO28_EVIDENCE.md`. Guarded symbol derived from the official 595 rectangle includes bidirectional AD bus, both Intel/Motorola functions of pins 5–6, open-drain INT and six explicit supply/ground pins. The generated `tmp/terra_cad/sja1000_preview/symbol.png` was visually inspected. Official 2.05 × 0.60 mm SO28 lands retained; courtyard ±5.95 × ±9.5 mm covers maximum body, 0.15 mm protrusions and 0.25 mm margin. Default silk accepted and optional hand footprint omitted. Exact fresh rebuild and `library_current` passed with fallback disabled. Focused tests **45 passed, 515 subtests passed**, one external warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate.

---

# Latest progress: AVIA HX711 completed

Live queue: **298 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 87 open and 245 blocked**. Twenty-two outcomes since the 125-outcome checkpoint. Completed the HX711 CAD review: AVIA/HX711 is specified by catalogue taxonomy while the separate procurement fields are blank, an identity limitation disclosed in `component_records/DISPLAY_RENDER_AVIA_HX711_SO16_EVIDENCE.md`. The manufacturer-authored datasheet pp2,9 matches `Analog_ADC:HX711` on all 16 pin signals and gives 10.10 × 4.10 mm maximum SOP-16L body, 5.80–6.20 mm span, 1.27 mm pitch and 0.39–0.48 mm lead width. Official SOIC-16 lands retained; ±3.7 × ±5.4 mm courtyard encloses maximum body and pads. Default silk accepted, optional hand footprint omitted. Exact fresh rebuild and `library_current` passed with fallback disabled. Focused tests **43 passed, 514 subtests passed**, one external warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate.

---

# Latest progress: Cypress CY2308 completed

Live queue: **297 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 88 open and 245 blocked**. Twenty-one outcomes since the 125-outcome checkpoint. Completed CY2308SXI-1: exact manufacturer identity, package and 16-pin table are recorded in `component_records/DISPLAY_RENDER_INFINEON_CY2308_SO16_EVIDENCE.md`. A tightly guarded symbol derived from the official 595 rectangle replaces all pins and electrical types with the CY2308 table, and the generated symbol was visually inspected at `tmp/terra_cad/cy2308_preview/symbol.png`. Official SOIC-16 lands retained; a ±3.7 × ±5.4 mm courtyard covers the 9.982 × 3.987 mm maximum body and lands. Default silk accepted and optional hand footprint omitted. Targeted fresh regeneration, manifest and `library_current` passed with fallback disabled. Focused tests: **44 passed, 513 subtests passed**, one external warning. Full `cad_review --verify` reported **zero consistency errors**; physical sign-off remains separate.

---

# Earlier progress: Cypress CY2308 evidence

CY2308SXI-1 remains open. Its exact identity, sixteen explicit pins, package drawing and candidate KiCad SOIC-16 pad measurements are recorded in `component_records/DISPLAY_RENDER_INFINEON_CY2308_SO16_EVIDENCE.md`. No exact installed official symbol was found. The stock SOIC-16 courtyard falls 0.041 mm short of maximum body length plus 0.25 mm clearance; derive a guarded exact-pinout symbol and courtyard correction, verify pad tolerances, rebuild and test before release. Current queue remains 296 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 89 open and 245 blocked.

---

# Latest progress: Toshiba lead-form investigation

Live queue: **296 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 89 open and 245 blocked**. Twenty outcomes since the 125-outcome checkpoint. Investigated TLP701(TP,F): the exact distributor listing identifies surface mount, but the available 2006 Toshiba package 11-5J1 drawing does not establish the TP lead contact geometry. The installed SSO-6 candidate's opposing pad copper gap measures 6.38 mm despite its `Clearance7mm` name; board creepage and clearance are application-specific and the courtyard also needs a maximum-body check. Recorded the precise remaining evidence in the queue, retained the recheck and disabled fallback, regenerated only this part, and confirmed zero approved assets. Full `cad_review --verify` reported **zero consistency errors**; physical sign-off remains separate. CY2308SXI-1 investigation started: the local Cypress datasheet pp1–2 and 12 confirms the exact 16-pin SOIC ordering code and pinout; inspect symbol availability, package drawing and pads before any selection.

---

# Latest progress: Lite-On optocouplers

Live queue: **296 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 90 open and 244 blocked**. Nineteen outcomes since the 125-outcome checkpoint. Completed LTV-817S-TA1-C and LTV-217-B-G using the Lite-On datasheets `tmp/terra_cad/sheets/j479.pdf` p5 and `j480.pdf` p3, with identity and durable manufacturer links in `DISPLAY_RENDER_LITEON_LTV817S_RESEARCH.md` and `DISPLAY_RENDER_LITEON_LTV217_RESEARCH.md`. Both use the verified PC817 pinout. The LTV-817S retains 1.52 × 1.78 mm compatible lands, accommodates its stated lead-span, foot, lead-width and pitch tolerances, and has ±5.8 × ±2.8 mm courtyard for its maximum body and pads. The smaller LTV-217's package-specific SOP-4 lands were widened from 0.6 to 0.8 mm to accommodate maximum lead width and pitch tolerance; ±4.25 × ±1.7 mm courtyard encloses the maximum package and pads. Corrected source pins and body dimensions. Default silk accepted; optional hand footprints omitted. Exact-part regeneration, manifests and `library_current` passed with fallback disabled. Focused and reviewed-masters tests: **49 passed, 512 subtests passed**, one external pytest warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Board-level isolation depends on complete layout and application. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: Vishay and Toshiba optocouplers

Live queue: **294 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 92 open and 244 blocked**. Seventeen outcomes since the 125-outcome checkpoint. Completed Vishay SFH6106-1X001T using datasheet document 83666 Rev. 1.9 pp1,7 and `DISPLAY_RENDER_VISHAY_SFH6106_SMD4_EVIDENCE.md`. SFH6106 has collector at pin 3 and emitter at pin 4, the reverse of the common PC817; a guarded symbol variant corrects those numbers. Its guarded land variant follows Vishay's 1.52 × 1.78 mm SMD pads, 8.00 mm inner gap and 2.54 mm pitch, with ±5.8 × ±2.7 mm courtyard covering the maximum package and pads plus margin. Source pins and body dimensions corrected; default silk accepted, optional hand footprint omitted. Exact-part regeneration, manifest and `library_current` passed with fallback disabled. Focused and reviewed-masters tests: **47 passed, 510 subtests passed**, one external pytest warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Board-level isolation depends on the complete circuit layout and application.

Moved Toshiba TLP185(GB-TPL,SE to blocked: catalogue and cited supplier text both truncate the orderable; establish the complete ordering code and its SE variant. Toshiba datasheet Rev. 4.0 p9 shows a 2.54 ±0.25 mm pitch and nominal 0.4 mm lead width. The candidate official SOIC-4 has only 0.55 mm pad width, leaving 0.075 mm per side before manufacturing and placement variation, and the original courtyard does not give 0.25 mm beyond maximum body width. Obtain applicable land guidance or establish tolerance-aware lands and courtyard after exact identity. Fallback remains disabled and no assets were approved. For the open Lite-On LTV-817S-TA1-C, datasheet p5 confirms 1.2 ±0.1 mm lead width, 1.0 ±0.25 mm foot length, 2.54 ±0.25 mm pitch and 10.16 ±0.3 mm span; the Vishay SMD lands above may be mechanically compatible, but review tolerances and enlarge the courtyard for Lite-On's 7.0 × 5.1 mm maximum body before reuse. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: Toshiba MFSOP6 optocouplers

Live queue: **293 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 94 open and 243 blocked**. Fifteen outcomes since the 125-outcome checkpoint. Completed TLP127(TPL,U,F) and TLP124(BV-TPL,F) using Toshiba datasheets p1 and exact-orderable evidence in `DISPLAY_RENDER_TOSHIBA_TLP127_MFSOP6_EVIDENCE.md` and `DISPLAY_RENDER_TOSHIBA_TLP124_MFSOP6_EVIDENCE.md`. Their 11-4C1 drawings specify 6.6–7.4 mm lead span, 2.54 mm pitch, 0.4 mm nominal lead width and at least 0.5 mm lead foot. The package-specific official 1.2 × 0.8 mm lands cover the stated foot range and leave 0.05 mm minimum toe beyond maximum lead span. A guarded variant retains those lands and expands the courtyard to ±4 × ±2.15 mm for maximum body and lead envelope plus margin. The TLP127 Darlington symbol and TLP185 phototransistor symbol were separately matched to the respective pin configurations (1 anode, 3 cathode, 4 emitter, 6 collector); corrected source pins and body dimensions. Default silk accepted and optional hand footprint omitted. Exact-part regeneration, manifest and `library_current` passed with fallback disabled. Focused optocoupler tests: **5 passed**; reviewed-masters regression: **40 passed, 509 subtests passed**; one external pytest warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Board-level isolation depends on complete layout and application. TLP185(GB-TPL,SE remains open: its source orderable is truncated and needs exact identity, package and land review. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: FOD817AS surface-mount optocoupler

Live queue: **291 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 96 open and 243 blocked**. Thirteen outcomes since the 125-outcome checkpoint. Completed onsemi FOD817AS using Fairchild FOD817 datasheet pp1,5–6 and the manufacturer package/exact-orderable evidence in `DISPLAY_RENDER_ONSEMI_FOD817AS_SMD4_EVIDENCE.md`. The official PC817 graphic has the verified anode, cathode, emitter and collector order. A guarded surface-mount variant uses the manufacturer's 1.3 × 1.5 mm pads at 9.0 mm row pitch and 2.54 mm pin pitch; its ±5.5 × ±2.8 mm courtyard encloses the 10.46 mm maximum lead span and 7.0 × 5.1 mm maximum body plus margin. Corrected the inherited catalogue body dimensions. Default silk accepted; optional hand footprint omitted. Exact-part regeneration, manifest and `library_current` passed with fallback disabled. Focused optocoupler and reviewed-masters tests: **45 passed, 507 subtests passed**, one external pytest warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Board-level isolation depends on the complete circuit layout and application. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: Broadcom SO-8 optocouplers

Live queue: **290 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 97 open and 243 blocked**. Twelve outcomes since the 125-outcome checkpoint. Completed HCPL-0501-500E and HCPL-0600-500E using Broadcom/Avago manufacturer datasheets pp1–4,6 and exact-ordering tables. Guarded official symbol adaptations distinguish phototransistor base VB from logic enable VE, preserve LED polarity and both NC pins, and mark the open-collector output. The previously approved machine and hand assets were both re-reviewed and updated to manufacturer-recommended 1.90 × 0.64 mm lands with 7.49 mm outer span and 3.69 mm row gap; ±4 × ±3 mm courtyards cover maximum package including flash and 0.25 mm margin. Corrected catalogue source body dimensions to nominal 5.080 × 3.937 × 3.175 mm and added measured tolerance references. Default silk accepted. Both exact parts were regenerated and passed manifest and `library_current` with fallback disabled. Focused and reviewed-masters tests: **43 passed, 506 subtests passed**, one external pytest warning; focused tests passed again after metadata correction. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Board-level isolation depends on the full circuit layout and application. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# In progress: Broadcom optocoupler footprints

Live queue remains **288 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 99 open and 243 blocked**. Ten outcomes since the 125-outcome checkpoint. Reviewed the retained partial footprints for HCPL-0501-500E and HCPL-0600-500E against cached manufacturer datasheets `tmp/terra_cad/sheets/j108.pdf` and `j109.pdf`, page 6. Manufacturer recommendations use 1.90 × 0.64 mm pads and 7.49 mm outer span, leaving 3.69 mm between pad rows. Retained footprints use 1.95 × 0.60 mm pads and 6.90 mm outer span, leaving 3.00 mm; insulation-layout equivalence remains unproven. Their stepped courtyard reaches only ±2.70 mm at the body centre, short of the ±2.981 mm needed for the 5.461 mm maximum package including flash plus 0.25 mm margin. The exact-orderable evidence is already recorded in `DISPLAY_RENDER_BROADCOM_HCPL0501_SO8_EVIDENCE.md` and `DISPLAY_RENDER_BROADCOM_HCPL0600_SO8_EVIDENCE.md`. KiCad offers `Isolator:6N135` as a candidate for 0501 and `Isolator:HCPL-0600` for 0600; inspect actual graphics and pins, including 0501 VB versus 0600 enable, before use. Next evaluate manufacturer-based lands and courtyard and re-review both approved footprint assets before any promotion; retain the current partial approvals and fallback restrictions until then. Queue entries contain the specific evidence. The last full verifier had zero consistency errors. Preserve the known shared `needs_review` packaging issue.

---

# Latest progress: Nexperia dual-supply transceiver

Live queue: **288 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 99 open and 243 blocked**. Ten outcomes since the 125-outcome checkpoint. Completed 74LVC4245APW,118 using the exact-orderable manufacturer evidence already recorded in `DISPLAY_RENDER_TSSOP24_BATCH01_EVIDENCE.md` and Nexperia Rev 14 pp3–4,12. The guarded 74HC245-derived symbol maps A0–A7 and B0–B7, active-low OE and VCCB on both pins 23 and 24, unlike the TI variant. Nexperia SOT355-1 and TI PW0024A package drawings agree on lead pitch, lead span, body dimensions, foot length, lead width and maximum protrusions; the TI example lands are compatible. The courtyard encloses maximum body and protrusions. Default silk accepted; optional separate hand-solder omitted. Exact-part regeneration, manifest and `library_current` passed with fallback disabled. Both transceiver and reviewed-masters tests: **44 passed, 504 subtests passed**, one external pytest warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: TI dual-supply transceiver

Live queue: **287 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 100 open and 243 blocked**. Nine outcomes since the 125-outcome checkpoint. Completed SN74LVCC4245APWR against TI SCAS584O pp3,20,25–27: the exact orderable, separate VCCA/VCCB and ground pins, active-low OE, bidirectional A/B buses and NC at pin 23. A guarded 74HC245 symbol adaptation and PW0024A example-land variant preserve the manufacturer's pinout, 1.5 × 0.45 mm pads and 0.65 mm pitch, with a courtyard enclosing maximum package and end protrusions. Default silkscreen accepted; optional separate hand-solder pattern omitted. Exact-part regeneration, manifest and `library_current` passed with fallback disabled. Focused reviewed-masters and transceiver tests: **42 passed, 503 subtests passed**, one external pytest warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate.

For the open Nexperia 74LVC4245APW,118, existing `DISPLAY_RENDER_TSSOP24_BATCH01_EVIDENCE.md` links the exact orderable to the manufacturer ordering table. Its SOT355-1 drawing (datasheet Rev 14 p12) matches the TI PW0024A drawing's body, lead span, lead width, pitch, foot length and maximum protrusions; that supports evaluating the same land geometry, though Nexperia pin 23 is VCC(B) rather than NC and A/B channels are numbered 0–7. A separate guarded electrical symbol, source-pin review, footprint validation and exact-part regeneration are still required before approval. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: PH connector evidence

Live queue: **286 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 101 open and 243 blocked**. Eight outcomes since the 125-outcome checkpoint. Reviewed five BOOMELE PH-2A, PH-3A, PH-4A, PH-5A and right-angle PH-6AW entries and moved them to blocked with variant-specific evidence requirements. The attached drawings omit numbered mating orientation. PH-2A and the PH-4A 180-degree series provide different example hole guidance; the latter includes PH-3A and PH-5A but its applicability to the specific purchased items remains to be confirmed. The separate right-angle PH-6AW needs its own PCB-hole and lead-tolerance drawing. Inspected installed JST vertical masters and retained the individual recheck decisions. Exact-part regeneration preserved empty needs-review manifests and disabled fallback. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: TI octal bus switch

Live queue: **286 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 106 open and 238 blocked**. Three outcomes since the 125-outcome checkpoint. Completed SN74CBTLV3245APWR against TI SCDS034N pp4,14–16 and the existing exact-orderable evidence. A guarded adaptation of the official ten-channel FET switch symbol removes two channels and maps all eight passive A/B pairs, the single active-low enable, NC and supplies to the TI pinout. The PW0020A variant uses TI's example 1.5 x 0.45 mm lands and a courtyard enclosing maximum body and protrusions. Default silk retained; the separate hand-solder pattern is optional and omitted. Exact-part regeneration, manifest and `library_current` passed with fallback disabled. Focused reviewed-masters and new bus-switch tests: **42 passed, 502 subtests passed**, one external pytest warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: TI boost converter

Live queue: **285 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 107 open and 238 blocked**. Two outcomes since the 125-outcome checkpoint. Completed TPS613222A against TI SLVSDY5E pp3,25,31–33: the 5 V device and five-pin DBV orderables, SW/GND/NC/VOUT/NC pin functions, manufacturer example lands and maximum package envelope. The catalogue does not establish a purchased packaging suffix. The exact reviewed SOT-23-5 variant uses 1.1 x 0.6 mm lands at 2.6 mm row spacing, a courtyard enclosing maximum body plus protrusions, and a passive SW pin for ERC. Corrected the source package limits, retained default silkscreen and omitted the optional unreviewed hand-solder variant. Exact-part regeneration, manifest and `library_current` passed with fallback disabled. Focused regulator and reviewed-masters suites: **49 passed, 501 subtests passed**, one external pytest warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: Toshiba Darlington and TI boost review

Live queue: **284 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 108 open and 238 blocked**. One outcome since the 125-outcome checkpoint. Moved ULN2003AFWG to blocked after matching its seven driver channels and common clamp cathodes to the official symbol. Toshiba p10 has a 0.25 mm positional tolerance at maximum material condition for the leads; obtain a recommended SOL16 land or documented analysis of the 0.60 mm candidate lands before footprint approval. Corrected the previous drawing transcription: body width is 3.81–3.99 mm and overall lead span 5.84–6.20 mm. Preserved the existing empty needs-review manifest and fallback restriction. For open TPS613222A, TI package addendum p25 shows all listed TPS613222A orderables use five-pin DBV; pp31–33 give example lands and stencil. Review its symbol, published land pattern, courtyard and regeneration; do not assert an unverified purchased suffix. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Checkpoint: 125 wider-ingestion outcomes

Live queue: **284 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 109 open and 237 blocked**. Since the 100-outcome checkpoint, 11 open parts were completed and 14 moved to blocked. Most recently completed MCP1700T-3302E/TT against Microchip DS20001826F pp11,18-19,29: exact 3.3 V orderable, GND/VOUT/VIN numbered pins, recommended SOT-23 lands and maximum body plus protrusions. Its guarded footprint variant uses 1.05 x 0.65 mm pads and a courtyard covering maximum body and lands; default silkscreen retained. Suppressed automatic selection of the separate, unreviewed hand-solder footprint for this exact reviewed selection. Exact-part regeneration, manifest and `library_current` passed with fallback disabled. Focused reviewed-masters and SOT regulator suites: **48 passed, 500 subtests passed**; after adding the no-hand-footprint assertion, the focused regulator suite passed **8 tests**. One external pytest warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. [Representative symbol previews](terra_cad_review_symbol_previews.png); [TC33X contact sheet](../parts/electronic_potentiometer_trimmer_through_hole_10_kilo_ohm_bourns_tc33x_2_103e/data/kicad/contact_sheet.png) contains a bare 3D board because the component model did not render. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: APDS-9960 and unresolved CCS811 land evidence

Live queue: **283 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 110 open and 237 blocked**. Twenty-four outcomes since the 100-outcome checkpoint; classification changes are included. Completed Broadcom APDS-9960 against AV02-4191EN pp1,35: exact orderable, eight numbered functions, manufacturer-suggested PCB lands, optical orientation and maximum package envelope. Corrected nominal source dimensions, selected exact official masters and regenerated only this part; manifest and `library_current` passed, fallback disabled. Its courtyard extends 0.15 mm beyond the maximum body. Optical cover and isolation remain board/system design considerations. For CCS811B-JOPR, Figure 25 establishes the chamfered centre land; the installed footprint uses overlapping pad 11 copper/mask/paste shapes. Verify paste coverage and overlap with assembly evidence, and establish the maximum package envelope: Figure 24 gives 2.7 x 4.0 mm BSC, while the installed courtyard is only 0.15 mm beyond nominal. The default silkscreen is acceptable. Focused reviewed-masters and CCS811 suites: **42 passed, 499 subtests passed**, one external pytest warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: unidentified connector, LED and switch entries

Live queue: **282 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 115 open and 233 blocked**. Nineteen outcomes since the 100-outcome checkpoint. Ten previously open generic entries are now blocked with specific evidence requirements: five connectors, one RGB LED and four switches. Their source records lack a verified exact orderable and drawing; the slide-switch legacy ID is a lead requiring verification. Exact-part regeneration preserved their empty needs-review manifests and disabled project fallback through individual recheck decisions. Two microSD entries retain their existing unapproved generic symbols; their queue notes explain the need for exact socket and card-detect evidence. No CAD was approved for these cases. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: XLSEMI 5 V buck converter

Live queue: **282 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 125 open and 223 blocked**. Nine outcomes since the 100-outcome checkpoint. Completed XL1509-5.0E1 against XLSEMI XL1509 Rev 2 pp2–4,13: exact 5 V tape-and-reel SOIC order, eight numbered functions including active-low enable, compatible official SOIC-8 lands and maximum body. The reviewed exact master selection enables a guarded courtyard; individual regeneration and `library_current` passed with fallback disabled. Focused decisions suite: **90 passed**, one external pytest warning; full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. For open SP232EEN-L/TR, Exar p5 confirms a MAX232-compatible numbered symbol; its p15 cites JEDEC MS-012 AC but gives basic dimensions without explicit body limits, which still require evidence. For open TC7660EOA713, Microchip C04-057C includes body and lead profile and maximum-material-condition position tolerances; verify land coverage or obtain the recommended PCB land pattern. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Previous progress: ADI RS-232 and onsemi monostable SOIC-16

Live queue: **281 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 126 open and 223 blocked**. Eight outcomes since the 100-outcome checkpoint. Completed ADM202EARNZ-REEL against ADI ADM202E/ADM1181A Rev C pp1,5,14–15, with all 16 numbered pins and the R-16 package checked. Completed 74VHC123AMX against onsemi 74VHC123A Rev 1 pp1–2,7,9, including both active-low trigger/clear inputs, outputs and external timing pins; timing pins are passive in the generated symbol. Both use their functionally compatible official graphical masters and retained official SOIC-16 lands with exact-selection guarded courtyards enclosing maximum body and pads. Exact-part regeneration and `library_current` passed for each; fallback disabled. Focused decisions suite: **89 passed**, one external pytest warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Wide-body IR2110/12/13 remain open: the manufacturer SOIC pin numbering differs from the installed PDIP symbol, and land fit against the specified positional tolerance needs defensible evidence. Continue open reviews, revisit blocked families, and preserve the known shared `needs_review` packaging issue.

---

# Previous progress: ST SO16 RS-232 transceivers

Live queue: **279 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 128 open and 223 blocked**. Six outcomes since the 100-outcome checkpoint. Completed ST202CDR, ST202ECDR, ST232CDR and ST232EBDR against their individual ST order tables, pin tables and narrow SO16 drawing 0016020D. Selected pin-compatible MAX202 or MAX232 symbols with exact ST descriptions; retained compatible official pads and applied a guarded shared courtyard for the maximum body and pad envelope. Each exact part was regenerated and checked against `library_current`; fallback stays disabled. Manufacturer datasheets are cached and cited in each queue row; symbol metadata links the exact distributor listing because a manufacturer-hosted PDF URL was not verified. Focused combined suites: **127 passed, 495 subtests passed**, one external warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Previous progress: TI TL431ACLP shunt reference

Live queue: **275 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 132 open and 223 blocked**. Two outcomes since the 100-outcome checkpoint. Completed exact bulk TL431ACLP against TI SLVS543S: pins 1 K, 2 A, 3 REF, and straight-lead LP0003A drawing. A guarded TO-92 master variant uses TI's 1.07 × 1.50 mm lands, 0.85 mm finished holes, and a maximum-body courtyard; exact-part regeneration and `library_current` passed. Body dimensions in the source are explicitly labelled as maxima. The generic automatic component diagram is schematic and does not represent the physical lead arrangement; use the manufacturer drawing and KiCad footprint. Corrected an existing bus-switch regression to check the generated symbol after its reviewed passive-pin overrides instead of the unmodified KiCad master; the rebuilt symbol is also independently covered in the decision suite. Combined focused suites: **123 passed, 491 subtests passed**, one external warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Previous progress: Littelfuse 451-series fuse

Live queue: **274 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 133 open and 223 blocked**. One outcome since the 100-outcome checkpoint. Completed 0451001.MRL against the Littelfuse 451/453 datasheet and order table; its official KiCad lands match the recommended layout and the courtyard encloses the maximum body and lands. Corrected the catalogue dimensions, regenerated the individual diagrams and thumbnails, and checked exact-part regeneration and `library_current`. A focused regression checks both passive pins, the lands and courtyard; the decisions suite has **82 passed**, one external warning. Full `cad_review --verify` reports **zero consistency errors**, with physical sign-off separate. TI TL431ACLP remains open: its exact bulk ordering confirms straight leads, and the candidate symbol's numbered passive pins agree with TI, but the standard TO-92 master has undersized holes and a courtyard that needs evaluation and adjustment against the maximum body. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Previous checkpoint: 100 wider-ingestion outcomes

Live queue: **273 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 134 open and 223 blocked**. Since the 75-outcome checkpoint, 24 open parts were completed and one was moved to blocked. Most recently completed Bourns TC33X-2-103E and TC33X-2-105E using the manufacturer's order table, terminal diagram and recommended SMD lands. Corrected legacy through-hole metadata and reversed CCW/CW source labels (pin 1 CCW, pin 2 wiper, pin 3 CW), retained the recommended KiCad copper and enlarged the guarded courtyard for the maximum body. Bourns recommends reflow; separate hand-solder pattern not selected. Removed an inaccurate source illustration that put all three terminals on one side, and regenerated the affected diagrams and thumbnails; the generic placeholder is not a mechanical drawing. Exact-part regeneration and `library_current` passed. Focused decisions suite **81 passed**, one external warning; full `cad_review --verify` **zero consistency errors**, physical sign-off separate. [Representative symbol previews](terra_cad_review_symbol_previews.png); [TC33X KiCad contact sheet](../parts/electronic_potentiometer_trimmer_through_hole_10_kilo_ohm_bourns_tc33x_2_103e/data/kicad/contact_sheet.png) shows the footprint and a bare board because the 3D component model did not render. Continue open reviews and revisit blocked families; preserve the known shared `needs_review` packaging issue.

---

# Latest progress: TI supervisor and Diodes regulator

Live queue: **271 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 136 open and 223 blocked**. Completed TL7705BIDR against TI's exact orderable, pin functions and package; its sourcing reset output is represented as open emitter, and its sinking reset output as open collector. Completed AP2127K-3.3TRG1 against Diodes' exact orderable, pin functions and suggested land pattern; a guarded footprint variant uses the manufacturer's copper dimensions and a verified courtyard, and the separately selected hand-solder footprint was checked. Both were regenerated individually and checked against `library_current`. Focused decisions suite: **79 passed**, one external warning. Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Twenty-three outcomes since the 75-outcome checkpoint. Continue open reviews and revisit blocked families; preserve the known shared packaging issue.

---

# Latest progress: Everlight through-hole phototransistors

Live queue: **269 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 138 open and 223 blocked**. Completed PT204-6B and PT333-3B using the individual Everlight package drawings, emitter/collector numbering, flat-side orientation and maximum lead and flange dimensions. Their guarded LED-derived footprints have remapped numbering, 1.5 mm finished holes, 2.0 mm copper and enlarged courtyards; the symbols use emitter 1 and collector 2. Targeted regeneration and `library_current` passed for each. Focused decisions suite: **77 passed**, one external warning; full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Twenty-one outcomes since the 75-outcome checkpoint. Boom PH connector drawings investigated so far do not establish numbered orientation; those reviews remain open pending evidence. The IR2110/12/13 wide SOIC manufacturer PDFs confirm lead assignments and MS-013AA geometry, but their 0.49 mm maximum lead width and 0.25 mm positional tolerance need evaluation against the 0.60 mm KiCad pad width before release; queue notes record the source pages. Continue open reviews and revisit blocked families; preserve the known shared packaging issue.

---

# Previous progress: Infineon SO-8 MOSFETs

Live queue: **267 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 140 open and 223 blocked**. Completed IRF7413TRPBF, IRF7832TRPBF, IRF7404TRPBF and IRF7416TRPBF using individual International Rectifier datasheets and existing exact-order Infineon product/qualification research. Separate N-channel and P-channel official symbols retain all three source, gate and four drain pins; shared guarded MS-012AA courtyard retains verified compatible KiCad lands and encloses maximum package and flash. Targeted regeneration and `library_current` passed for each. Symbol metadata links the applicable manufacturer product page because an exact public PDF URL has not been established. Focused decisions suite: **75 passed**, one external warning; full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Nineteen outcomes since the 75-outcome checkpoint. Continue open reviews and revisit blocked families; preserve the known shared packaging issue.

---

# Latest progress: Infineon self-oscillating gate drivers

Live queue: **263 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 144 open and 223 blocked**. Completed IR21531STRPBF and IRS2153DSTRPBF using their exact manufacturer product/order tables, individual data sheets, eight numbered pins and MS-012AA package drawings. Guarded shared courtyard encloses the larger maximum body and mould flash while retaining compatible KiCad copper. The IR21531 drawing gives conflicting metric/inch flash values; its larger 0.25 mm metric value was used conservatively. Exact-part regeneration and `library_current` passed. Focused decisions suite: **71 passed**, one external warning; full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Fifteen outcomes since the 75-outcome checkpoint. Continue open reviews and revisit blocked families; preserve the known shared packaging issue.

---

# Latest progress: Nexperia HEF4060 counter

Live queue: **261 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 146 open and 223 blocked**. Completed HEF4060BT,653 against the exact manufacturer product table and HEF4060B Rev 10. Manufacturer Fig. 2 confirms zero-based output labels, so a guarded 4060 master variant applies Nexperia Q3–Q13 names, identifies CEXT and REXT as oscillator output nodes, and preserves the falling-edge RS input and active-high master reset. All numbered pins, the existing SOT109-1 lands and enlarged courtyard were checked; exact-part regeneration and `library_current` passed. Focused decision regressions: **69 passed**, one external warning; full `cad_review --verify`: **zero consistency errors**, with physical sign-off separate. Thirteen outcomes since the 75-outcome checkpoint. Continue open reviews and revisit blocked families; preserve the known shared packaging issue.

---

# Latest progress: Nexperia analog switch and shift register

Live queue: **260 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 147 open and 223 blocked**. Completed HEF4053BT,653 and 74HC4094D,653 against the exact manufacturer product tables and individual datasheets, all numbered pins and SOT109-1 geometry. The HEF4053 X/Y/Z channels match manufacturer channels 1/2/3 with active-high inhibit and passive analog terminals; the 4094 has active-high strobe and output enable, three-state parallel outputs and two differently clocked serial outputs. Exact-part regenerated assets and `library_current` passed; guarded SOT109-1 courtyard retains official copper. On the still-open HEF4060BT,653, manufacturer Figure 2 confirms the generic symbol uses one-based divider stage labels, but oscillator-node labels and pin shapes still need a manufacturer-specific verified variant. Focused decisions tests: **68 passed**, one external warning. Full `cad_review --verify`: **zero consistency errors**; physical sign-off remains separate. Twelve outcomes since the 75-outcome checkpoint. Continue open reviews and revisit blocked families; preserve the known shared packaging issue.

---

# Latest progress: Nexperia SO16 logic

Live queue: **258 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 149 open and 223 blocked**. Completed HEF4027BT,653 and HEF4021BT,653 against their individual manufacturer identity, numbered pins and functional diagrams. The dual JK symbol has independent units, active-high set/clear and positive-edge clocks; the shift register has active-high asynchronous parallel load and the correct three outputs. The guarded SOT109-1 courtyard retains the official SOIC-16 lands and covers the maximum body and end protrusions. Each part was regenerated and `library_current` checked. On the still-open 24-pin transceivers, Nexperia 74LVC4245A pin 23 is VCC(B) whereas TI SN74LVCC4245A pin 23 is NC; the queue now records that difference and the need for distinct verified symbols. Focused decision tests: **66 passed**, one external deprecation warning. Full `cad_review --verify`: **zero consistency errors**; physical sign-off remains separate. Ten outcomes since the 75-outcome checkpoint. Continue open reviews and revisit blocked families; preserve the known shared packaging issue.

---

# Previous progress: TI 10-bit bus switch

Live queue: **256 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 151 open and 223 blocked**. Completed SN74CBTD3384PWR against TI SCDS025R: exact order code, all 24 numbered pins, both active-low enables, ten switched A/B pairs and level-shifting identity checked. The pin-compatible rectangular CB3Q symbol is corrected to passive bus terminals, and the new guarded PW0024A courtyard retains the official copper while accommodating the maximum package including end flash. Exact-part regeneration, a separate rebuild regression and `library_current` passed. Focused decision tests: **64 passed**, one external deprecation warning. Full `cad_review --verify`: **zero consistency errors**; physical sign-off remains separate. Eight outcomes since the 75-outcome checkpoint. Continue the open reviews and revisit blocked families; shared packaging remains untouched and its known `needs_review` issue remains.

---

# Previous progress: dual PNP transistors

Live queue: **255 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 152 open and 223 blocked**. Completed Diodes Incorporated BCM857BS-7-F after confirming its exact ordering code, matched-pair PNP pinout and manufacturer SOT363 suggested pads. The previously approved SOT-363 artwork and numbering are retained while copper follows the manufacturer dimensions and the courtyard covers maximum body and pads. Exact-part regeneration and `library_current` passed. CBI MMDT3906DW remains partially approved and is now blocked: its maximum 0.35 mm lead width equals the KiCad pad width and its specified outer lead spacing varies from 1.20 to 1.40 mm versus the nominal 1.30 mm pad spacing. Obtain CBI land or tolerance evidence before full release. Focused decision tests: **63 passed**, one external deprecation warning. Full `cad_review --verify`: **zero consistency errors**; physical sign-off remains separate. Seven outcomes since the 75-outcome checkpoint. Continue open reviews and revisit blocked groups; preserve the known shared packaging issue.

---

# Previous progress: onsemi SOIC-8 PWM controllers

Live queue: **254 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 154 open and 222 blocked**. Completed onsemi UC2842BD1R2G, UC3842BD1R2G and UC3844BD1R2G using their individually verified order codes and case 751-07 package drawing. The correct 3842 or 3844 graphical symbol is selected for each, COMP pin 1 is corrected to the error-amplifier output, and the guarded courtyard retains the official copper while covering the manufacturer's maximum body and protrusions. Targeted regeneration and `library_current` passed for each. The ST UC3845BD1013TR family datasheet verifies the UC3845BD1 package and pinout, but the cached document does not establish the full 1013TR suffix; retain its open status pending exact manufacturer evidence. Focused suite: **112 passed and 450 subtests passed**, one deselected and one external warning. Full-queue `cad_review --verify` reported **zero consistency errors**; physical sign-off remains separate. Continue open reviews and revisit blocked groups; preserve the known shared packaging issue and do not rebuild shared packages.

---

# Latest progress: TI SOIC-8 PWM controllers

Live queue: **251 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 157 open and 222 blocked**. Completed UCC2802DTR and UCC38C40DR after checking their individual TI order codes and pin functions. Each uses the pin-compatible UC3842 graphic with COMP pin 1 corrected to output, plus a guarded reusable D0008A courtyard enclosing maximum body end protrusions while retaining official copper pads. Targeted regeneration and `library_current` passed for both. Focused suite: **109 passed and 447 subtests passed**, one deselected and one external deprecation warning; full-queue `cad_review --verify` reported **zero consistency errors**. Physical sign-off remains separate. Continue open reviews, then revisit blocked groups; preserve the known shared packaging issue and do not rebuild shared packages.

---

# Current checkpoint: 75 wider-ingestion outcomes

Live queue: **249 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 159 open and 222 blocked**. Since the 50-outcome checkpoint, 15 open parts were completed and 10 were moved to blocked with individual evidence. Since the preceding progress entry, completed CD4067BM96, CD74HC4514M96, SN74CBT3244DWR, TPIC6B595DWR, UC3854DWTR and TL494CN. All had exact manufacturer order, numbered pin and package checks, targeted regeneration and `library_current` verification; exact selections and evidence are in the registries and queue. The DW16/20/24 courtyard transforms retain official copper and cover maximum package protrusions; the TL494CN PDIP uses 1.0 mm finished holes to accommodate the documented lead and position tolerances while retaining standard pad centres and copper. The TPIC6B595 datasheet pin table repeats a pin number for SRCK; its pin figure and three separate test circuits consistently place SRCK on pin 13 and DRAIN5 on pin 15. [Representative bus switch and open-drain shift-register symbol previews](terra_cad_review_symbol_previews.png). Focused regressions passed 107 tests and 445 subtests (one deselected, one external deprecation warning); full-queue verification reported zero consistency errors. Physical sign-off remains separate. Continue all open reviews and revisit blocked families; shared packaging remains untouched and the known `needs_review` packaging issue remains.

---

# Latest progress: TI PWM controller

Live queue: **243 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 165 open and 222 blocked**. Completed TL594CDR using the pin-compatible `Regulator_Controller:TL494` graphical master, exact TI identity and SOIC-16 package. Corrected FEEDBACK pin 3 to input per TI SLVS052J table 4-1, and gated the part-specific review override on the exact reviewed symbol and footprint. Targeted regeneration, `library_current` and the focused feedback/guard regression passed. Full `cad_review --verify`: **zero consistency errors**; physical sign-off remains separate. Continue open reviews and investigate blocked families. Shared packaging remains untouched; the known `needs_review` packaging issue remains.

---

# Latest progress: quad differential receivers

Live queue: **242 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 166 open and 222 blocked**. Completed AM26LS32ACDR and DS90LV032ATMX/NOPB using the pin-compatible `Interface:AM26LV32xD` graphical master with exact device metadata and SOIC-16. Checked all four differential polarities and tri-state outputs, complementary common enables, exact order codes, package and courtyard, targeted regeneration and `library_current`. Moved SN65LVDS32DR to blocked: manufacturer identifies a quad LVDS receiver but the established ID and durable source classify it as a driver; a compatible graphical master is documented pending a stable taxonomy correction. Focused regression: **49 passed, 1 deselected** (one external pytest deprecation warning); full `cad_review --verify` reports **zero consistency errors**, with physical sign-off separate. Continue open reviews and revisit blocked families. Shared packaging remains untouched; the known `needs_review` packaging issue remains.

---

# Latest progress: TI regulator family and line driver

Live queue: **240 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 169 open and 221 blocked**. Completed AM26LS31CDR with the exact official quad driver master and SOIC-16, after checking both enable polarities, all differential outputs, order code, package, generated pins and lands; `library_current` passed. Revisited five TI TPS763/TPS793 regulators and documented their shared SOT-23-5 protrusion/courtyard issue, available hand-solder candidate and larger paste lands, and revision-dependent TPS793 pin 4 in the queue and blocked decisions. Guards remain. Focused regression: **47 passed, 1 deselected** (one external pytest deprecation warning). Full `cad_review --verify`: **zero consistency errors**, physical sign-off separate. Continue 169 open reviews and investigate blocked families; shared packaging remains untouched and the known `needs_review` packaging issue remains.

---

# Latest progress: receiver and EEPROM evidence

Live queue: **239 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 175 open and 216 blocked**. Revisited TI SN75189ADR and Microchip AT93C86A-10SU-2.7-T. Both moved from open to blocked after recording exact pin maps and specific remaining symbol, order-suffix and courtyard evidence in the live queue and `TERRA_CAD_BLOCKED_DECISIONS.md`. Their recheck guards and disabled fallback remain. Full-queue `cad_review --verify` reports **zero consistency errors**; physical sign-off remains separate. The cached TI TPS763 and TPS793 datasheets list five open regulator order codes and are the next candidates for family review. The known shared packaging issue remains; do not rebuild shared packages. Continue the open queue and investigate blocked families.

---

# Latest progress: analog switches and XNOR gate

Live queue: **239 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 177 open and 214 blocked**. Since the preceding checkpoint, completed TI CD4016BM96, SN74HC266DR, CD4052BM96 and CD4053BM96. CD4016's dedicated guard now accepts only its exact reviewed symbol and footprint; removing or changing the selection reinstates the guard. The XNOR symbol preserves the approved machine and hand footprints and explicitly marks all four open-drain outputs as `open_collector`. The two analog multiplexers use TI D0016A package evidence and independently verified channel truth tables. Corrected the earlier SN74LVC1G57DBVR record to explicitly include the available, checked hand-solder footprint. Moved two Toshiba SSOP5 logic gates to blocked for full order identity and unresolved protrusion/land evidence, with candidate symbols noted. Targeted builds and `library_current` passed for each release. Focused suite: **46 passed, 1 deselected**; reviewed-masters suite: **40 passed and 432 subtests passed**. Full-queue `cad_review --verify` reported **zero consistency errors**; physical sign-off is separate. Continue the 177 open reviews and revisit blocked families. Shared packaging remains untouched; the known `needs_review` packaging issue remains.

---

# Latest progress after 50 outcomes

Live queue: **235 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 183 open and 212 blocked**. Released TI SN74LVC1G57DBVR using the exact configurable-gate KiCad symbol and official SOT-23-6 footprint after checking TI pinout, order code, lead fit and maximum body including protrusions against the stepped courtyard. Targeted regeneration and `library_current` passed; focused regression suite: **42 passed, 1 deselected**. CD4016BM96 has a promising four-unit switch symbol, but its dedicated source guard correctly prevented release during trial regeneration; the exact decision and guarded files were restored. See its queue evidence. Last full-queue verification at the preceding checkpoint had zero consistency errors. Continue reviewing the open queue and revisit blocked groups; shared packaging remains untouched.

---

# Current checkpoint: 50 wider-ingestion outcomes

Live queue: **234 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 184 open and 212 blocked**. Since the wider-ingestion handoff, completed 36 and moved 14 to blocked after individual investigation. Since the previous checkpoint, completed one 128K EEPROM and two TI RS-485 transceivers, checking exact order codes, pin functions, official lands and courtyard, targeted regeneration and `library_current`. Eight Infineon half-bridge drivers require a courtyard solution for their 0.25 mm side-protrusion allowance; some also require exact tape-suffix evidence. Three TI SN75451B/SN75453B peripheral drivers require function-specific AND/OR open-collector symbols; the PDIP also needs its package drawing and hole fit. See [blocked decisions](TERRA_CAD_BLOCKED_DECISIONS.md) and the live queue for individual evidence. Focused suite: **41 passed, 1 deselected**. Full-queue `cad_review --verify`: **zero consistency errors**; this does not substitute for physical sign-off. Fallback remains disabled. Continue all open reviews and revisit blocked families. Shared packaging remains untouched; the known `needs_review` packaging issue remains.

---

# Current checkpoint: serial EEPROM family

Live queue: **231 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 198 open and 201 blocked**. Since the preceding checkpoint, completed seven additional I2C EEPROMs and four serial EEPROMs. Some I2C parts use A0–A2, while the 24LC01B and 24LC08B leave those pins unconnected; similar 93-series EEPROMs differ between an organization input and an NC pin. SPI variants preserve active-low CS, WP and HOLD and the data directions. Manufacturer example land sizes can differ from the installed standard KiCad lands; the reviewed SOIC lands cover the specified lead positions and span tolerances. Individual manufacturer evidence and generated-master selections are in the live queue and registries. Targeted regeneration and `library_current` passed for each part. The focused suite passed **38 tests, 1 deselected** and full-queue verification found **zero consistency errors**. Continue the open queue, then revisit blocked families. No shared packaging was rebuilt; the known `needs_review` packaging issue remains.

---

# Previous checkpoint: 25 wider-ingestion outcomes

Live queue: **220 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 209 open and 201 blocked**. Since the wider-ingestion handoff, completed 22 parts and moved three NXP transceivers to blocked with specific unresolved evidence and courtyard questions. Completed parts comprise five TI timers, ten dual amplifiers, two single amplifiers, one comparator and four Microchip EEPROMs. The latest EEPROM review confirmed that the AT24C04C uses A1 and A2 while the 24LC02B, 24LC16B and AT24C16C leave pins 1–3 unconnected; pin-compatible official graphical masters retain exact-part metadata. Checked exact order codes, manufacturer pinouts, fitted lands and courtyards, regenerated each selected part, and verified `library_current`. Fallback remains disabled. The focused suite passed **27 tests, 1 deselected**. See the queue for individual evidence and [blocked groups](TERRA_CAD_BLOCKED_DECISIONS.md) for the three new NXP transceivers. The packaging issue remains: do not rebuild shared packages. Continue the 209 open reviews and revisit blocked families.

---

# Previous checkpoint: resumed wider ingestion

Live queue: **203 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 229 open and 198 blocked**. Released TI NE555DR, SA555DR, TLC555CD, TLC555CDR and TLC555IDR after checking their exact orderable codes, p3 pin assignments and D0008A package drawings in the linked TI datasheets. The TLC555 datasheet calls pin 8 VDD; KiCad calls the same supply VCC. The official SOIC-8 machine lands, courtyard and numbered pins were checked; default artwork is accepted and no separate official hand-solder footprint is available. Exact reviewed-master rows replace only those five recheck decisions; fallback remains disabled. Regenerated each part and verified `library_current`. The focused suite passed **10 tests, 1 deselected**. Full-queue verification reported **zero consistency errors**. Continue with remaining open reviews, then revisit blocked families. Do not rebuild shared packages: the trial found that `needs_review` can retain footprints which packaging still includes.

---

# Previous checkpoint for the December owner decisions

**198 complete, 6 pilot_complete, 28 partial_approved, 14 not_applicable, 234 open and 198 blocked.** Of the 234 open IDs, 222 were reopened for default artwork and 12 were already pending. Six reopened IDs also retain approved assets, bringing the approved partial total to 34. All 34 missing hole and slot sets have been generated. The [active instructions](TERRA_CAD_REVIEW.md) supersede older silkscreen and applicability rules. The next step is the [five-part trial](TERRA_CAD_FIVE.md). No shared package was rebuilt.

## Historical checkpoints

## G-Switch GT-TC026X tactile switch

Live queue: **164 complete, 6 pilot_complete, 496 blocked, 12 open**. G-Switch GT-TC026X-HXXX-LX drawing rev X1, hosted in the Bus Pirate project, specifies a surface-mount 3.35 +/-0.1 mm square body, 3.95 +/-0.05 mm terminal span, and contact pairs 1/2 and 3/4. The legacy ID incorrectly says through-hole and the old drawing described a 6 mm package. The manufacturer recommends four 1.25 x 0.7 mm lands at x +/-1.875 and y +/-1.0 mm. The source project footprint matches these lands but its silk intersects the body envelope; installed official Alps SKRK has a different two-land pattern. Corrected metadata and paired pins, retained the manufacturer drawing, removed the old preview drawing, archived originals, disabled fallback and rebuilt an empty blocked manifest. Identify the order suffix and verify a suitable official surface-mount footprint and symbol, contact mapping, clearance and hand-solder applicability. Focused suite: **62 passed and 394 subtests passed**, one AnyIO warning. Continue all 12 open reviews and revisit blockers; shared packaging remains untouched.

---

# Current checkpoint: SKR_K tactile switch identity

Live queue: **164 complete, 6 pilot_complete, 495 blocked, 13 open**. The generic SKR_K label does not establish a full part number. The official KiCad Alps SKRK footprint cites SKRKAHE020, whereas the Easyduino ESP32 project identifies its fitted switch as XUNPU TS-1088-AR02016. An Alps SKRK announcement lists 3.9 x 2.9 x 2.0 mm for SKRKAAE010 and SKRKACE010 but lacks the assembly drawing and does not identify the generic item. Kept the candidate document, removed unsupported dimensions and terminal drawing, archived originals, disabled fallback and rebuilt an empty blocked manifest. Identify the actual purchased part and obtain its manufacturer drawing before verifying contacts, lands, clearance and official masters. Focused suite: **60 passed and 394 subtests passed**, one AnyIO warning. Continue all 13 open reviews and revisit blockers; shared packaging remains untouched.

---

# Current checkpoint: C&K PTS636 tactile switch

Live queue: **164 complete, 6 pilot_complete, 494 blocked, 14 open**. C&K PTS636 series catalogue 7 Oct 2020 pp1–5 identifies a 6.0 x 3.5 mm series body and SPST normally-open action. The unspecified order suffix leaves SMT G/J/F lead style, height and ground terminals unresolved. The official KiCad PTS636Sx25SMTRLFS footprint is a candidate for a particular variant only. Corrected the old 6 x 6 mm metadata, removed unverified drawing and pin numbers, retained the manufacturer catalogue, archived originals, disabled fallback and rebuilt an empty blocked manifest. Obtain the full ordering code and verify its lands, circuit and ground mapping, clearance, official masters and hand-solder applicability. Focused suite: **58 passed and 394 subtests passed**, one AnyIO warning. Continue all 14 open reviews and revisit blockers; shared packaging remains untouched.

---

# Current checkpoint: Yageo ANT3216LL00R2400A antenna

Live queue: **164 complete, 6 pilot_complete, 493 blocked, 15 open**. Located Yageo product specification V0 (saved locally), pp3–4: nominal 3.20 x 1.60 x 1.20 mm, each +/-0.15 mm; marked S1 is the feed and S2 is a soldering point. The datasheet depicts an evaluation-board layout, matching circuit and copper geometry, and does not say S2 is ground. No exact official KiCad master was found in the installed library. Corrected metadata, removed the generic unverified drawing and pins, archived originals, disabled fallback and rebuilt an empty blocked manifest. Verify a compatible official footprint and symbol with the specified lands, S1/S2 mapping, RF matching and keepout, and hand-solder applicability. Focused suite: **56 passed and 394 subtests passed**, one AnyIO warning. Continue the 15 open reviews and revisit blockers; shared packaging remains untouched.

---

# Previous checkpoint: Infineon SLB9665 TPM

Live queue: **164 complete, 6 pilot_complete, 492 blocked, 16 open**. Infineon SLB9665 datasheet rev 1.2 pp9–11,19 distinguishes VQ/XQ PG-VQFN-32-13 from TT/XT TSSOP-28 and specifies 0.5 mm pitch, a 3.6 +/-0.1 mm exposed pad and a grounded 3.6 mm recommended land. The former footprint has a 3.1 mm exposed land, and the preview incorrectly used 0.625 mm pitch and a 2.1 mm exposed pad. Installed official `Interface:SLB9665xT` represents the TSSOP-28 variant and cannot be substituted for the VQFN pinout. Removed unsupported geometry and pin assignments, archived originals, saved the datasheet, disabled fallback and rebuilt an empty blocked manifest. Confirm exact order suffix and locate a compatible official QFN symbol and footprint, comparing pins, EP, paste and clearance with the manufacturer. Focused suite: **54 passed and 394 subtests passed**, one AnyIO warning. Continue the 16 open reviews and revisit blockers; shared packaging remains untouched.

---

# Previous checkpoint: Infineon SLB9670 TPM

Live queue: **164 complete, 6 pilot_complete, 491 blocked, 17 open**. Infineon SLB9670 datasheet rev 1.4 p15 specifies PG-VQFN-32-13: 5 x 5 mm body, 0.5 mm pitch, 3.6 +/-0.1 mm exposed pad and 3.6 x 3.6 mm recommended exposed land, grounded. The previously selected KiCad footprint has a 3.1 mm exposed land; its adequacy is not established. The preview incorrectly depicted 0.625 mm pitch and a 2.1 mm exposed pad. Removed unsupported preview geometry and pin assignments, archived originals, saved the datasheet, disabled fallback and rebuilt an empty blocked manifest. Find and verify an official symbol, correct peripheral and ground mapping, and a compatible official footprint against Infineon's recommended lands and paste pattern; determine hand-solder applicability. Focused suite: **52 passed and 394 subtests passed**, one AnyIO warning. Continue remaining reviews and revisit blockers; shared packaging remains untouched.

---

# Previous checkpoint: Walsin RFCMF1220100M4T common-mode filter

Live queue: **164 complete, 6 pilot_complete, 490 blocked, 18 open**. SparkFun's source schematic links the Walsin RF Filter catalog; p71 (PDF p74) identifies RFCMF1220100M4T as a 1.20 x 2.00 x 1.00 mm common-mode filter, not the legacy Coilcraft 12 x 10 mm transformer. Corrected the manufacturer and nominal dimensions while retaining the legacy ID. The catalog has no numbered terminals or PCB land recommendation. SparkFun's footprint and official KiCad Coilank ACM2012 candidate have different pad geometry and numbering, so neither is verified as a release master. Obtain Walsin's approval specification or verified lands and terminal mapping, and check candidate clearance and hand-solder applicability. Removed unsupported drawing and pin assignments, saved the catalog, archived originals, disabled fallback and rebuilt an empty blocked manifest. Focused suite: **52 passed and 394 subtests passed**, one AnyIO warning. Continue the remaining open reviews and revisit blockers; shared packaging remains untouched.

---

# Previous checkpoint: Huaneng MLT-8530 buzzer

Live queue: **164 complete, 6 pilot_complete, 489 blocked, 19 open**. The badge source BOM identifies P1 as C94599; JLCPCB and LCSC identify that as Jiangsu Huaneng MLT-8530, not Murata, and describe a passive externally driven 8.5 x 8.5 x 3.3 mm electromagnetic buzzer. Retained the legacy ID but corrected manufacturer and nominal dimensions. The source board has four 2.3 mm square pads at x/y +/-3.55 mm: +, -, DUMMY1 and DUMMY2. The old preview incorrectly showed only two lands; removed it and unsupported pin numbering, archived originals and flagged legacy previews. The supplier-linked drawing returned HTTP 403, so confirm its terminal geometry, polarity, dummy pads, body tolerances, lands and clearances against the manufacturer drawing before selecting official masters. Fallback disabled; rebuilt blocked manifest is empty. Focused suite: **54 passed and 394 subtests passed**, one AnyIO warning. Continue the remaining open reviews and revisit blockers; broader repository suite failures are recorded below. Shared packaging remains untouched.

---

# Previous checkpoint: ML414H cell identity conflict

Live queue: **164 complete, 6 pilot_complete, 488 blocked, 20 open**. The legacy ID calls the ML414H a 6.8 mm Maxell cell, but SparkFun's ML414H_IV01E library identifies a Seiko cell and links Seiko Instruments PFB0802EJM414-10A, which specifies 4.8 mm diameter x 1.4 mm height, 3 V and 1 mAh. The one-page sheet lacks the IV01E terminal drawing or PCB lands, and project usage is not proof of every purchased variant. Preserved the legacy ID while removing the unsupported body and terminal drawing from current records and generators; retained the candidate PDF and identity conflict as evidence, archived originals, flagged stale previews, disabled fallback and rebuilt an empty blocked manifest. Determine actual manufacturer and suffix, then verify terminals, polarity, land pattern, clearance and official masters. Focused suite: **54 passed and 394 subtests passed**, one AnyIO warning. Continue remaining open reviews and revisit blockers; broader repository suite failures are recorded below. Shared packaging remains untouched.

---

# Previous checkpoint: RocketScream project micro-USB

Live queue: **164 complete, 6 pilot_complete, 487 blocked, 21 open**. The RocketScream MICRO-USB project footprint has five 0.65 mm pitch SMT contacts and four plated shield holes: two round 0.7 mm drills and two 0.7 x 1.1 mm slots. Its project symbol maps 1–5 VBUS, D-, D+, ID and GND and 6–9 shield. RocketScream is the library source, not a confirmed physical connector manufacturer; the project footprint is not a manufacturer drawing. Removed unsupported manufacturer, order number, body dimensions and the generated drawing that incorrectly depicted overlapping surface-mount shield pads. Originals are archived and stale previews flagged; fallback disabled and rebuilt blocked manifest has no assets. Identify the actual connector and verify its manufacturer drawing, pad and shield mapping, hole fit, board-edge offset, mating clearance and official masters. Focused suite: **52 passed and 394 subtests passed**, one AnyIO warning. The broader repository suite's five failures are recorded below. Continue the 21 open reviews and revisit blockers; preserve shared packaging.

---

# Previous checkpoint: HYDZ HYG-9605B buzzer

Live queue: **164 complete, 6 pilot_complete, 486 blocked, 22 open**. Xinghua Huayu's HYG-9605B 5V approval specification v1.1 p2 confirms a 9.6 +/-0.3 x 9.6 +/-0.3 x 5.0 +/-0.5 mm body, an active 4–7 V buzzer and opposing polarity-marked contacts. The previous package drawing incorrectly put both terminals on one edge, and the drawing has no numeric contact labels or PCB land recommendation. Removed unsubstantiated geometry and numbers from generators and records, saved the datasheet, disabled fallback, archived originals and rebuilt an empty needs_review manifest. Obtain or engineer and verify a PCB land pattern, polarity mapping, maximum body and silk clearance, official masters and hand-solder applicability. Existing previews are flagged unverified. Focused suite: **52 passed and 394 subtests passed**, one AnyIO warning. The broader run finished: **181 passed, 393 subtests passed, 5 failed** in test_agents for missing generated Roboclick actions, a manifest file_test mismatch, missing navigation, unexpected root label files, and missing local README links. These repository-wide failures require separate investigation; preserve shared packaging. Continue remaining open reviews and revisit blockers.

---

# Previous checkpoint: Worldsemi WS2812B-B/W

Live queue: **164 complete, 6 pilot_complete, 485 blocked, 23 open**. LCSC C114586 identifies WS2812B-B/W and links Worldsemi WS2812B V5; its p2 specifies 5 x 5 mm body, 5.4 mm terminal span, 1.57 mm height, default +/-0.05 mm and 1 VDD, 2 DOUT, 3 VSS, 4 DIN. The official LED:WS2812B symbol matches the pin functions, and LED_SMD:LED_WS2812B_PLCC4_5.0x5.0mm_P3.2mm matches the recommended 1.5 x 0.9 mm lands and orientation. Maximum nominal-tolerance body clears the central silk inner edge by 0.115 mm; confirm assembly placement tolerance for production. No separate hand-solder master was invented. Source metadata and reviewed selection were updated, generated masters compared against emitted pins and pads, and library_current passed. Focused regression: **58 passed, 394 subtests**, one AnyIO warning. The broader run including test_agents remains live in session 28049; poll that handle. Continue the remaining open reviews and revisit blockers, preserving pending decisions and shared packaging.

---

# Previous checkpoint: unspecified 1.27 mm socket

Live queue: **163 complete, 6 pilot_complete, 485 blocked, 24 open**. The generic 1.27 mm 2x5 surface-mount socket had inherited Kinghelm KH-2.54FH-1X3P-H8.5 / C2932670 evidence and dimensions from an unrelated 2.54 mm 1x3 through-hole socket. Removed that reference, dimensions and assumed contact geometry from its generators and current records, and marked its existing previews unverified. Choose the actual part and obtain its order-specific manufacturer drawing before verifying numbering, lands, body tolerances, mating clearance and official KiCad masters. Its fallback is disabled and blocked manifest is empty; originals are archived under tmp/terra_cad/open_clearance_originals. Two new targeted tests passed. The larger suite including test_agents was still running at checkpoint; poll its existing session 28049 for the result. Shared packaging remains untouched.

---

# Previous checkpoint: Alps and Switronic tactile switches

Live queue: **163 complete, 6 pilot_complete, 484 blocked, 25 open**. The Alps Alpine SKRPACE010 catalogue confirms a 4.2 x 3.2 x 2.5 mm body and contact pairs 1/2 and 3/4. The installed PTS810 footprint matches the recommended lands but has only 0.04 mm clearance from the nominal body to the silkscreen's inner edge; obtain formal tolerances and verify contact mapping and clearance before selection. The Switronic IT-1109S manufacturer catalogue identifies a 4.5 x 4.5 mm body, 3.8 mm height and the same physical contact pairs; corrected a 6 mm placeholder that referred to a different catalog family. Its four-land layout and identity are documented in the queue; locate an appropriate official footprint and verify body tolerances, pin mapping and hand-solder applicability. Both records retain disabled fallback, have rebuilt empty blocked manifests, archived originals and local manufacturer PDFs. The focused suite passed **144 tests and 393 subtests**, with one AnyIO deprecation warning. The previously noted expanded-suite crimp annotation failure remains unresolved. Continue the 25 open reviews and revisit blockers; preserve shared packaging and pending decisions.

---

# Previous checkpoint: reverse header, MAX II CPLD and yellow LCD

Live queue: **163 complete, 6 pilot_complete, 482 blocked, 27 open**. BOOMELE C3413 is a 2 mm 1x40 reverse-bent header; removed unrelated Samtec 2.54 mm dimensions and reference, and require the exact bent-leg drawing and PCB layout. JLC C5358 lists EPM1270T144C5N as 20 x 20 mm TQFP-144; corrected the 10 x 5 mm placeholder. Installed CPLD_Altera:EPM1270T144 is a symbol candidate but both cited handbook and JLC PDF returned 403; confirm 144-pin bank map, package and lands. Cached research for generic yellow 16x2 LCD assigned C965802 / XL-1608UYC-06, explicitly described as a discrete yellow LED; rejected the association, removed its unverified module identity, dimensions and pinout, invalidated stale generated page payload, and replaced the affected part README with a review notice. Select the actual LCD and verify its drawing. All three have disabled fallback and rebuilt empty blocked manifests; originals and affected README archived. Focused suite: **140 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. The previous expanded-suite crimp annotation failure remains unresolved. Continue remaining open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: BOOMELE DC power jack

Live queue: **163 complete, 6 pilot_complete, 479 blocked, 30 open**. JLCPCB C3791 lists DC003With head 1.0 and a nominal 10 x 6.3 x 5 mm body; corrected its previous 10 x 5 mm placeholder in the generator and records. The local drawing is labeled DC-003A and shows three terminals plus two posts, but the exact correspondence to the ordered code is unconfirmed. The JLC-linked PDF returned HTTP 403 during this review. Obtain order-specific confirmation and verify numbered switched contacts, terminals and posts, finished holes, mating clearance and official masters. Original records and assets archived; guard disables fallback and rebuilt blocked manifest has no assets. Focused suite: **133 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. The previous expanded-suite crimp annotation failure remains unresolved. Continue remaining open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: BOOMELE 80-pin right-angle headers

Live queue: **163 complete, 6 pilot_complete, 478 blocked, 31 open**. Cached BOOMELE Du Pont family drawings show 2x40 right-angle examples with 101.6 mm length and 0.64 mm square pins at 2.54 mm pitch, and 80 mm length and 0.5 mm square pins at 2 mm pitch. Neither drawing identifies the catalogue order code or establishes numbering and sufficient finished-hole tolerances. Removed unsupported 203.2 x 2.48 mm dimensions and the incorrect generic vertical 2.54 mm drawing from both records and the generator; preserved the family evidence as unverified for the specific orders. Both fallback guards are in place, originals archived, and rebuilt blocked manifests contain no assets. Obtain exact order drawings and confirm numbering, orientation, mating clearance and drill fit before choosing masters. Focused suite: **131 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. The previous expanded-suite crimp annotation failure remains unresolved. Continue remaining open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: QT200H1201 display

Live queue: **163 complete, 6 pilot_complete, 476 blocked, 33 open**. The local Surenoo manual p5 identifies QT200H1201, its 34.6 x 47.8 x 1.9 mm display body excluding FPC, 12 flex contacts at 0.8 mm pitch, and pin names. The p5 backlight schematic labels A and K, while p7 calls LEDK positive and LEDA negative; obtain manufacturer clarification or verified measurement before relying on polarity. The exact board-side FPC connection and lands are also unconfirmed. Removed unsupported board-pad dimensions from generator and records, added the discrepancy to research notes, archived originals, disabled fallback and rebuilt an empty blocked manifest. Confirm connection method, orientation, compatible official symbol and footprint, and hand-solder applicability. Focused suite: **127 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. The previous expanded-suite crimp annotation failure remains unresolved. The two locally cached 80-pin header sheets are broad family drawings; their exact purchased bend/numbering still needs verification. Continue remaining open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: Vishay IRFL9014TRPbF transistor

Live queue: **163 complete, 6 pilot_complete, 475 blocked, 34 open**. The local Vishay IRFL9014 Rev F datasheet pp1,7 identifies IRFL9014TRPbF, SOT-223 pins 1 G, 2 D, 3 S and drain tab 4. Corrected the generator and records with electrical pins and body limits 6.30–6.70 x 3.30–3.70 mm, height 1.55–1.80 mm, overall width 6.71–7.29 mm and 2.30 mm pitch; removed the incorrect 10 x 5 mm dimensions. Candidate `Package_TO_SOT_SMD:SOT-223-3_TabPin2` uses duplicate pad 2 for the drain tab, requiring explicit mapping verification; its end silk inner edge touches maximum body length before placement allowance. Verify suitable clearance, land and thermal design, symbol and hand-solder applicability. Originals archived, fallback guarded and blocked manifest has no assets. Focused suite: **125 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. The previous expanded-suite crimp annotation failure remains unresolved. Yageo ANT3216LL00R2400A is still open; its exact datasheet was not found during initial checks. Continue remaining open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: U.FL connector identity

Live queue: **163 complete, 6 pilot_complete, 474 blocked, 35 open**. The U.FL row names I-PEX with a Hirose-like designation; the installed `Connector_Coaxial:U.FL_Hirose_U.FL-R-SMT-1_Vertical` cites Hirose U.FL-R-SMT-1(01), and its linked drawing returned HTTP 403. I-PEX MHF I catalogue p1 (`tmp/terra_cad/sheets/ipex_mhf_i_catalog.pdf`) identifies 3-pad 20279-001E-03 and 4-pad 20441-001E-01; the 20279 drawing is also cached. These are candidates, not proof of the purchased part. Confirm the manufacturer and complete order code, then verify the exact pin mapping, lands, RF keepout, official masters and hand-solder applicability. Removed unverified dimensions and pin drawing from generator and records, archived originals, disabled fallback and rebuilt a blocked manifest with no assets. Focused suite: **123 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. The earlier expanded-suite crimp annotation failure remains unresolved. Continue all open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: Wurth 61030621121 header

Live queue: **163 complete, 6 pilot_complete, 473 blocked, 36 open**. The Wurth 61030621121 record had conflicting 15.24 x 2.48 mm catalogue and 7.62 x 5.08 mm generated body dimensions, without verified provenance. The linked manufacturer PDF returned HTTP 403; no local exact drawing was found. Removed unverified dimensions, drawing and pin layout from source generation and records, disabled fallback, archived originals and rebuilt a blocked manifest with no assets. Obtain the exact mechanical and recommended PCB drawing, verify pin order, dimensions, orientation, lands and hand-solder applicability, then select official masters. Focused suite: **121 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. The previous expanded-suite crimp annotation failure remains unresolved. The next open U.FL row names I-PEX, but the installed candidate `Connector_Coaxial:U.FL_Hirose_U.FL-R-SMT-1_Vertical` describes a Hirose U.FL-R-SMT-1(01); its linked drawing returned HTTP 403. Confirm the purchased manufacturer and exact part number before treating this as a match; the row has not yet been fully reviewed. Continue the remaining open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: ATmega328P and JST easyC identity

Live queue: **163 complete, 6 pilot_complete, 472 blocked, 37 open**. Microchip ATmega328/P DS40001984A pp11,17,19-20,437 (`tmp/terra_cad/sheets/microchip_328p_cn.pdf`) identifies ATmega328P-MU in 32M1-A and requires bottom-pad ground; corrected all pin functions and removed erroneous geometry. Official ATmega328P-M symbol has a hidden passive GND pad 33, requiring verified connectivity. Its official EP3.1 footprint silk touches the maximum body before placement allowance; verify paste, land and hand-solder applicability and seek approved correction if necessary. JST GH catalogue p3 (`tmp/terra_cad/sheets/186.pdf`) does not list legacy SM04B-GH-TF; its similarly named SM04B-GHS-TB has different stated dimensions. Removed unsupported geometry and corrected source evidence; confirm purchased identity before selecting masters. Both fallback guards are in place, originals archived and blocked manifests have no assets. Focused suite: **119 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. Expanded suite: 128 passed and 1 failure in unrelated test_crimp_connectors.py::test_dimensioned_views_never_use_pcb_header_geometry, reproducible alone; its expected Envelope only annotation was absent. Continue remaining open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: CY2308 and ATF16V8B reviews

Live queue: **163 complete, 6 pilot_complete, 470 blocked, 39 open**. Cypress CY2308 Rev C pp1-2,12-13 (`tmp/terra_cad/sheets/j354.pdf`) identifies CY2308SXI-1 SOIC-16 and all pin functions. No exact installed symbol found; candidate SOIC-16 end silk is only 0.009 mm beyond the maximum body before placement tolerance, requiring assembly clearance and lands verification. Atmel ATF16V8B 0364K pp2,20,23 (`tmp/terra_cad/sheets/j483.pdf`) confirms ATF16V8B-15PU in 20P3 PDIP with 20 pins, 26.162 x 6.35 mm nominal body and 5.334 mm max height; corrected old placeholder dimensions. Installed symbol matches, but the candidate DIP-20 courtyard is 25.90 mm long versus maximum 26.924 mm body, and its 0.8 mm drill needs lead/fabrication allowance verification. Find acceptable masters or seek approval for footprint corrections. Both fallback guards are in place, originals archived, and blocked manifests have no assets. Focused suite: **104 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. Continue remaining open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: Taiyo Yuden LBMF1608T100K inductor

Live queue: **163 complete, 6 pilot_complete, 468 blocked, 41 open**. Taiyo Yuden LBMF1608T100K spec sheet p1 (`tmp/terra_cad/sheets/taiyo_lb.mp.pdf`) confirms 10 uH, two ends, 1.6 x 0.8 x 0.8 mm nominal with +/-0.2 mm body tolerances and termination length 0.45 +/-0.15 mm; catalogue identity remains inferred from the ID. Removed a generic gullwing drawing. Candidate official Inductor_SMD:L_0603_1608Metric has a silk edge at 0.45 mm, overlapping the maximum 0.50 mm body half-width by 0.05 mm; find an acceptable official footprint or seek approval for correction, obtain recommended PCB lands, and verify hand-solder applicability. Spec sheet lists reflow only. The generator has a fallback guard; originals were archived, and the blocked manifest has no assets. Focused suite: **101 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. Continue remaining open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: HX711 and ESP8285 IC reviews

Live queue: **163 complete, 6 pilot_complete, 467 blocked, 42 open**. Avia Semiconductor HX711 datasheet pp2,9 (`tmp/terra_cad/sheets/hx711.pdf`) establishes its 16 named pins and 9.90 x 3.90 mm nominal SOP body; official Analog_ADC:HX711 matches, but the linked SOIC-16 footprint end silk overlaps the 10.10 mm maximum body by up to 0.05 mm. Find an acceptable official master or seek approval for correction, and verify lands and hand-solder applicability. Espressif ESP8285 datasheet 2025.11 pp1,4-6,21 (`tmp/terra_cad/sheets/esp8285.pdf`) establishes ESP8285H16 (NRND), 32 peripheral contacts plus exposed ground pad 33, 5 x 5 x 0.85 mm nominal body and 0.90 mm maximum height; corrected pin functions and removed an erroneous drawing. No exact installed symbol found. Verify candidate QFN footprint and paste against manufacturer recommendations, and address catalogue Bluetooth classification, which the Wi-Fi datasheet does not establish. Both fallback guards are in place, originals archived and blocked manifests have no assets. Focused suite: **99 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. Continue remaining open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: ADE7953 and CC1020 IC reviews

Live queue: **163 complete, 6 pilot_complete, 465 blocked, 44 open**. Analog Devices ADE7953 Rev C pp9-10,69 (`tmp/terra_cad/sheets/ad_ade7953.pdf`) verifies ADE7953ACPZ CP-28-10 and 28 numbered pins plus a grounded exposed pad. Recorded these, corrected maximum height to 0.8 mm, removed the unverified drawing and cleared the old generic EP3.35 footprint and hand-solder selections. `Sensor:ADE7953xCP` matches the pinout, but its official linked LFCSP footprint silk touches the 5.10 mm maximum body; verify an acceptable official master or seek approval for a correction and inspect paste. TI CC1020 SWRS046I pp5-6 and p89 (`tmp/terra_cad/sheets/ti_cc1020.pdf`), TI package table and prior display research confirm the 7 x 7 mm RSS QFN with 32 pins and exposed analog ground; corrected placeholder dimensions and added pins. No exact installed CC1020 symbol was found; obtain RSS package and recommended land drawings to verify pad, paste, orientation and RF ground layout against the candidate official footprints. A device pad dimension alone does not prove PCB land size. Both fallback guards are in place, originals archived and rebuilt manifests have no assets. Focused suite: **95 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. Continue remaining open reviews and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: generic sensor identity review

Live queue: **163 complete, 6 pilot_complete, 463 blocked, 46 open**. The generic six-pin MQ entry lacks an exact gas-sensor model and manufacturer; the AM312 entry lacks a specific manufacturer, assembly revision, drawing and numbered pinout. Both have placeholder 10 x 5 mm dimensions, so obtain exact purchasing identities and manufacturer drawings before choosing masters; do not infer their pinout or mechanics. Fallback guards are in place, original files archived, and rebuilt blocked manifests have no assets. No sensor-family rows remain open. Focused suite: **91 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. Continue all remaining open families and revisit blockers; preserve pending approvals and shared packaging.

---

# Previous checkpoint: CCS811B-JOPR package and pin review

Live queue: **163 complete, 6 pilot_complete, 461 blocked, 48 open**. Manufacturer-authored ams CCS811 datasheet v1-00 pp4,26-27,29 cached at `tmp/terra_cad/sheets/ccs811.pdf` identifies CCS811B-JOPR as 10 leads and exposed ground pad, 4.0 x 2.7 mm and 1.1 mm maximum height; the legacy `lga_20` identifier is incorrect. Corrected generator and records to 11 numbered connections matching `Sensor_Gas:CCS811` and removed the generic drawing. PWM pin 4 and Sense pin 5 must connect. The official AMS LGA footprint's perimeter lands match Figure 25 but its silk inner edge touches the nominal body, leaving no placement allowance; verify or seek approval for a correction and check exposed-pad paste, orientation and hand-solder applicability. Guard disables fallback; regenerated manifest has no assets; originals archived. Focused suite: **89 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. Continue remaining open reviews and revisit blockers; preserve pending approvals and shared packaging.

---

# Previous checkpoint: BMV080 sensor and connector review

Live queue: **163 complete, 6 pilot_complete, 460 blocked, 49 open**. Bosch BMV080 datasheet BST-BMV080-DS000-12 pp14,16-17,27 is cached at `tmp/terra_cad/sheets/bmv080.pdf`. Verified and recorded 13 sensor contact functions and nominal 20.0 x 5.5 x 3.005 mm dimensions. Pin 13 must remain floating. The 13-way flex needs a separate 0.30 mm pitch FPC connector; manufacturer Figure 11 warns connector numbering can differ from sensor numbering. Select and verify a named compatible connector, sensor-to-connector mapping, symbol, footprint and mechanical clearances. The illustrative unverified drawing was removed, fallback guarded, originals archived, and the rebuilt blocked manifest has no assets. Focused suite: **87 passed, 393 subtests passed**, one pytest/AnyIO deprecation warning. Continue the remaining open reviews and revisit blockers. Preserve pending approvals and shared packaging.

---

# Previous checkpoint: optical sensor follow-up

Live queue: **163 complete, 6 pilot_complete, 459 blocked, 50 open**. Everlight ITR8105 and ITR8402-A JLC listings identify the products, but the manufacturer datasheet downloads attempted from LCSC returned HTTP 403 and Mouser attempts timed out. Their dimensions are generic placeholders and pinout, slot and lead geometry remain unverified. Lite-On LTR-507ALS-01 manufacturer PDF link returned HTML rather than a PDF; its eight placeholder pins and dimensions remain unverified, and its generic drawing was removed. Obtain accessible manufacturer sheets and verified masters for all three; assess optics, orientation, assembly and hand solder. Fallback guards are in place and rebuilt manifests have no assets. The blocked guide includes all 459 IDs; originals are archived. Focused suite: **85 passed and 393 subtests passed**, with one pytest/AnyIO deprecation warning. Continue all remaining open families and revisit blockers, preserving pending approvals and shared packaging.

---

# Previous checkpoint: SAM-M8Q GNSS follow-up

Live queue: **163 complete, 6 pilot_complete, 456 blocked, 53 open**. u-blox SAM-M8Q data sheet UBX-16012619 R04 and integration manual UBX-16018358 R07 are cached in `tmp/terra_cad/sheets/sam_m8q.pdf` and `sam_m8q_integration.pdf` from SparkFun. Recorded 20 numbered pins and nominal dimensions and removed the generic drawing. The installed official SAM-M8Q machine and HandSolder footprints both have silk at 7.86 mm from centre, width 0.12 mm; the maximum 15.90 mm body extends to 7.95 mm, so silk intrudes by up to 0.15 mm. Seek an appropriate official master or approval for a correction, verify pins, paste/lands and hand solder, and apply antenna ground-plane guidance. Fallback is disabled and the rebuilt manifest has no assets. The blocked guide includes all 456 IDs; originals are archived. Focused suite: **81 passed and 393 subtests passed**, with one pytest/AnyIO deprecation warning. No GNSS rows remain open; continue other open families and revisit blockers. Preserve pending approvals and shared packaging.

---

# Previous checkpoint: u-blox F10N GNSS follow-up

Live queue: **163 complete, 6 pilot_complete, 455 blocked, 54 open**. Manufacturer-authored u-blox NEO-F10N UBX-23002117 R03 and DAN-F10N UBXDOC-963802114-13074 R04 are cached in `tmp/terra_cad/sheets/neo_f10n.pdf` and `dan_f10n.pdf` from SparkFun's documentation archives. Recorded the 24- and 56-pin maps and nominal dimensions, removed the generic inaccurate drawings, disabled fallback and regenerated asset-free blocked manifests. NEO pins 1 and 3 are internally linked through 1 kohm. DAN Table 12 pin-state numbering conflicts with Table 11 pin assignments; seek manufacturer clarification before relying on Table 12. Both need confirmed ordering codes, verified official masters and mechanical/antenna placement review. The blocked guide includes all 455 IDs; originals are archived. Focused suite: **80 passed and 393 subtests passed**, with one pytest/AnyIO deprecation warning. Continue SAM-M8Q and remaining open families; revisit blockers, preserve pending approvals and shared packaging.

---

# Previous checkpoint: L86-M33 GNSS and IR2136 follow-up

Live queue: **163 complete, 6 pilot_complete, 453 blocked, 56 open**. Quectel L86 Hardware Design V1.3 pp9,13-14,42-44,49 (cached `tmp/terra_cad/sheets/gnss_2.pdf`) confirms exact L86-M33 is a 12-pin module, rather than the previous 18-pin placeholder. Corrected the numbered functions and nominal dimensions, removed the generic inaccurate drawing, disabled fallback and regenerated its asset-free blocked manifest. It still needs a verified official symbol and footprint and antenna placement guidance. IR2136STRPBF is also blocked: the linked Infineon family sheet returned HTTP 202 with no body and independent pin and package confirmation is needed. Its fallback is disabled and its asset-free manifest regenerated. The blocked guide includes all 453 IDs; originals are archived. Focused suite: **78 passed and 393 subtests passed**, with one pytest/AnyIO deprecation warning. Continue remaining GNSS and other open families and revisit blockers; preserve pending approvals and shared packaging.

---

# Previous checkpoint: driver follow-up

Live queue: **163 complete, 6 pilot_complete, 451 blocked, 58 open**. Toshiba ULN2003APG/AFWG datasheet pp1,10 (manufacturer-authored DigiKey mirror cached `tmp/terra_cad/sheets/toshiba_uln2003.pdf`), TI SN75451B SLRS021E pp3,17 (`tmp/terra_cad/sheets/ti_sn75451b.pdf`) and International Rectifier IR2520D PD60212 Rev C pp4,16-17 (`tmp/terra_cad/sheets/j366.pdf`) confirm the three exact part identities and numbered pins, now recorded in generator and records. ULN2003AFWG's official SOIC candidate has only 0.01 mm clearance to the maximum body at its end silk; verify manufacturing margin, land fit and the TI-derived symbol mapping. The TI SN75451BP needs a toleranced P 8 package drawing and verified dual AND open-collector symbol. IR2520DPBF's DIP candidate side silk lies within its minimum body; verify a suitable footprint, drilled holes, high-voltage clearance and symbol. Guards disable fallback and regenerated manifests have no assets; originals are archived. The blocked guide includes all 451 IDs. Focused suite: **76 passed and 393 subtests passed**, one pytest/AnyIO deprecation warning. IR2136STRPBF is the sole open driver; display research links an Infineon IR213 family PDF but current direct download returned HTTP 202 with no body, so seek an accessible manufacturer-authored source. Continue remaining open families and revisit blockers; preserve pending approvals and shared packaging.

---

# Current checkpoint: remaining CAN and RS-485 interface reviews

Live queue: **163 complete, 6 pilot_complete, 448 blocked, 61 open**; no open ic/interface rows remain. Philips SJA1000 pp3,5-6,64 (cached `tmp/terra_cad/sheets/nxp_SJA1000.pdf`) provides the SJA1000T pinout and SOT136-1 dimensions; recorded 28 pins and corrected nominal body to 17.9 x 7.5 mm. Its SOIC-28W candidate end silk intrudes into the maximum body; the N1,118 suffix and symbol still need verification. TI SN75176B SLLS101I pp3,20 (cached `tmp/terra_cad/sheets/ti_sn75176b.pdf`) confirms SN75176BP and all eight pins; recorded these, but the cached sheet omits the PDIP mechanical drawing and the installed SN75176AP symbol is a different A variant. Obtain the P package drawing and verify function and polarity before selecting masters. Exact-part guards disable fallback, originals are archived and rebuilt manifests have no assets. Blocked guide covers all 448 IDs. Focused suite: **73 passed and 393 subtests passed**, with one pytest/AnyIO deprecation warning. Continue the other 61 open reviews and revisit blockers; preserve pending approvals and shared packaging.

---

# Current checkpoint: four MaxLinear RS-232 reviews

Live queue: **163 complete, 6 pilot_complete, 446 blocked, 63 open**. Reviewed SP232EEN-L/TR, SP3232EBEN-L/TR, SP3223EEA-L/TR and SP3243EEA-L/TR against cached Exar/Sipex sheets; recorded numbered pins in the generator and source/working records. SP3223E pin 9 is R2IN per revision history and the Sipex diagram, despite the old Exar diagram typo. Corrected nominal SSOP body sizes for SP3223E and SP3243E. The exact SP3223E drawing has a wider body tolerance than the older Sipex sheet; the official candidate silk intrudes into its maximum envelope. SP3243E has a similar clearance issue based on the older sheet. SP3232EB and SP3243E need exact -L/TR ordering confirmation and current package evidence; SP232E nSOIC drawing gives basic body dimensions without explicit limits. All need verified symbols and assembly fit; details and next actions are in the blocked guide. Exact-part guards disable fallback, originals are archived and regenerated manifests have no assets. Focused suite: **71 passed and 393 subtests passed**, with one pytest/AnyIO deprecation warning. Continue all open reviews and revisit blockers, preserve pending approvals and shared packaging.

---

# Current checkpoint: ADM213E review

Live queue: **163 complete, 6 pilot_complete, 442 blocked, 67 open**. ADI ADM213E Rev E pp7,18,20, cached `tmp/terra_cad/sheets/j390.pdf`, confirms exact ADM213EARSZ-REEL and the 28-pin RS-28 SSOP package. Added all numbered pins to generator and records, including active-high EN and active-low SHDN, and corrected nominal body to 10.2 x 5.3 mm. The official SSOP-28 end silk intrudes into the 10.50 mm maximum body; a compatible verified footprint or approved correction and a functionally accurate symbol are still needed. ADM213E receivers 4 and 5 remain active during shutdown; do not substitute ADM211E without functional review. Guard disables fallback and rebuilt manifest has no assets; original records archived. The blocked guide contains all 442 IDs. Focused suite: **67 passed and 393 subtests passed**, with one pytest/AnyIO deprecation warning. Continue the remaining open reviews and preserve pending approvals and shared packaging.

---

# Previous checkpoint: Hall sensor review

Live queue: **163 complete, 6 pilot_complete, 441 blocked, 68 open**. Allegro ACS712-DS Rev 22 (cached `tmp/terra_cad/sheets/acs712.pdf`) confirms the previously generated eight family pins, but the catalogue lacks an exact ordering suffix and current range, and the package drawing lacks maximum body tolerances. Si7211-B-00-IV has a documented conflict between the five-pin catalogue/selection guide and three-pin device datasheet and product selector; Si7201-B-06-IV lacks confirmed purchase identity and accessible complete datasheet. Manufacturer SiLabs PDF requests returned HTTP 403; existing display research records link the manufacturer sources. All three exact-part fallback guards are in place and rebuilt manifests have no assets; originals are archived. The blocked guide includes all 441 IDs. Focused suite: **66 passed and 393 subtests passed**, with one pytest/AnyIO deprecation warning. Continue remaining open families; preserve pending approvals and shared packaging.

---

# Previous checkpoint: Holtek and unidentified regulator review

Live queue: **163 complete, 6 pilot_complete, 438 blocked, 71 open**. Holtek HT75xx-1 Rev 2.81 pp3-5,19, cached as `tmp/terra_cad/sheets/j507.pdf`, identifies HT7533-1 as a 3.3 V SOT-89 regulator with pins 1 GND, 2 VIN, 3 VOUT; those names are recorded in the generator and records. The official HT75xx-1-SOT89 symbol matches, but SOT-89-3 end silk intrudes into the 4.70 mm maximum body; tab connection and land fit also need confirmation. Generic SE5218 and SE5218ALG entries lack manufacturer, exact purchasing identity and pin/package evidence. All three have exact-part fallback guards and asset-free review manifests; originals are archived. The blocked guide contains every one of the 438 IDs. Focused suite: **169 passed and 401 subtests passed**, with one pytest/AnyIO deprecation warning. Continue open families while proposed policy approvals remain pending; preserve shared packaging.

---

# Previous checkpoint: power IC review

Live queue: **163 complete, 6 pilot_complete, 435 blocked, 74 open**. Reviewed XL1509-5.0E1, AP7361C 3.3 V U-DFN, SP706SEN-L/TR, RT9742CGJ5, UTC 78L05G-AB3-R and UC3854DWTR against cached or source manufacturer documentation. Recorded their numbered pins and corrected the UC3854 DW16 body to 10.3 x 7.5 mm nominal. AP7361C fixed-voltage pin 3 is NC, nominal height is 0.6 mm, and its previous incorrect four-sided QFN illustration was removed; its unnumbered ground pad and exact ordering code still need resolution. XL1509, RT9742 and UC3854 official candidate silkscreen enters the maximum package body; SP706 and UTC regulator need a toleranced assembly drawing and verified symbol. Details and concrete next actions are in the blocked guide. Exact-part guards disable fallback, originals are archived and rebuilt manifests have no assets. Guide matches all 435 blocked IDs. Focused suite: **166 passed and 401 subtests passed**, with one pytest/AnyIO deprecation warning. Continue open families and revisit blockers; preserve pending approvals and shared packaging.

---

# Previous checkpoint: remaining open logic devices

Live queue: **163 complete, 6 pilot_complete, 429 blocked, 80 open**; no open logic devices remain. Reviewed DG419DY-T1-E3, 74LCX16244MTDX, CD74HC4514M96, 74VHCT244AMTCX, SN74LVCC4245APWR and TPIC6B595DWR using cached manufacturer datasheets. Added numbered pins to the generator and records for the first five, and corrected three nominal body sizes. TPIC6B595 SLIS032D p3 conflicts internally: the diagram gives SRCK pin 13 and DRAIN5 pin 15, whereas the table gives both SRCK and DRAIN5 pin 15. No pins were assigned for that part pending authoritative corroboration. The other devices need checked symbols and/or package clearance or land pattern evidence; details are in the blocked guide. Exact-part guards disable fallback, originals are archived and rebuilt manifests have no assets. Guide matches all 429 blocked IDs. Focused suite: **157 passed and 401 subtests passed**, with one pytest/AnyIO deprecation warning. Continue all open families and revisit blockers; preserve pending approvals and shared packaging.

---

# Previous checkpoint: TI bus-switch review

Live queue: **163 complete, 6 pilot_complete, 423 blocked, 86 open**. Reviewed TI SN74CBT3244DWR, SN74CBTLV3245APWR and SN74CB3Q3257DBQR against cached manufacturer pin and package drawings. Recorded numbered pins and guarded all three against fallback. The official SOIC-20W, TSSOP-20 and SSOP-16 end silkscreens intrude into the maximum body/protrusion envelope; compatible verified footprints or approved project-specific corrections are needed, as are verified function-specific symbols. The SN74CB3Q3257 DBQ body is 3.81–3.98 mm wide despite the legacy ID's 4.4 mm. Original records were archived and rebuilt manifests are asset-free. The blocked guide matches all 423 IDs. Focused suite: **150 passed and 401 subtests passed**, with one pytest/AnyIO deprecation warning. Continue all open reviews, preserve pending approvals and shared packaging.

---

# Previous checkpoint: Nexperia SO16 logic review

Live queue: **163 complete, 6 pilot_complete, 420 blocked, 89 open**. Reviewed HEF4060BT, HEF4027BT, HEF4014BT, HEF4021BT, 74HC4094D and HEF4053BT manufacturer datasheets, cached as `tmp/terra_cad/sheets/j396.pdf`, `j428.pdf`, `j439.pdf`, `j440.pdf`, `j448.pdf`, `j451.pdf`. Recorded 16 numbered datasheet pins in generator and source/working records. HEF4014 uses synchronous parallel loading whereas HEF4021 uses asynchronous loading; do not substitute by pin similarity. KiCad 4xxx:4060 uses output labels one greater than the Nexperia data; verify divider-stage mapping and oscillator pins explicitly. 74HC4094 OE is active high; HEF4053 E is active low. SOT109-1 drawing has maximum 10.0 mm body plus 0.15 mm protrusion per side; official SOIC-16 end silk inner edge is 5.0 mm and has no maximum-body clearance. All six need compatible verified lands, symbol and clearance checks. Guards disable fallback, originals are archived and rebuilt manifests have no assets. Guide matches all 420 blocked IDs. Focused suite: **146 passed and 401 subtests passed**, with one pytest/AnyIO deprecation warning. Continue all open reviews, preserve pending approvals and shared packaging.

---

# Previous checkpoint: IDC box-header review

Live queue: **163 complete, 6 pilot_complete, 414 blocked, 95 open**. Reviewed cached supplier drawings for JLC C5665, C3406, C3405 and C5661: three 2.54 mm 2x5/2x8/2x10 and one 2 mm 2x5 straight IDC headers. Drawings provide grid, nominal body and recommended drill information, but are generic series documents without exact order-specific identity or full numbered mapping relative to the key; C3406 and C3405 catalogue fields include erroneous 2x5 descriptive text. Three official 2.54 mm Connector_IDC candidates have 1.0 mm drills on the matching nominal grid, subject to keyed orientation, finished-hole, body and mating checks; no matching 2 mm 2x5 vertical IDC master found in the installed Connector_IDC library. Existing 10 x 5 mm body values are placeholders, not verified. Guards disable fallback, originals are archived and regenerated manifests require review with no assets. Guide matches all 414 blocked IDs. Focused suite: **139 passed and 401 subtests passed**, with one pytest/AnyIO deprecation warning. Continue all open reviews, preserve pending approvals and leave shared packaging untouched.

---

# Previous checkpoint: Inolux LED identity conflict

Live queue: **163 complete, 6 pilot_complete, 410 blocked, 99 open**. No diode reviews remain open. The `electronic_led_1206_bottom_green` record identifies IN-S126ATG, but Inolux IN-S126AT series v1.0 pp1,8-9 explicitly describes this exact part as top-emitting, contrary to the legacy ID. SparkFun currently names the same part; decide whether the intended device is this top-emitter or obtain an exact bottom-emitting part. Manufacturer page 1 gives 1 K, 2 A, nominal 3.2 x 1.5 x 1.1 mm and 1.5 x 1.5 mm lands at 3.2 mm centres; the KiCad generic 1206 candidate has different lands at 2.8 mm centres, requiring compatibility review. Corrected the generator's false bottom-facing assertion, retained the conflict guard with fallback disabled, archived original records and regenerated an asset-free blocked manifest. Manufacturer PDF is cached as `tmp/terra_cad/sheets/inolux_in_s126at.pdf`. Guide matches all 410 blocked IDs. Focused suite: **134 passed and 401 subtests passed**, with one pytest/AnyIO deprecation warning. Continue all open reviews, preserve pending policy approvals and leave shared packaging untouched.

---

# Previous checkpoint: CD4067B analog multiplexer

Live queue: **163 complete, 6 pilot_complete, 409 blocked, 100 open**. TI SCHS052D confirms CD4067BM96 DW SOIC and its 24 numbered pins; updated generator and source/working records, and corrected nominal body from 10 x 5 to 15.4 x 7.5 mm. The installed HEF4067BT symbol is a cross-vendor candidate requiring explicit mapping and electrical verification. The official SOIC-24W footprint's end silkscreen lies within the maximum body envelope before mold protrusions; compatible land and clearance evidence is required. Exact-part guard disables fallback, original records are archived, and the regenerated manifest requires review with no assets. Guide matches all 409 blocked IDs. Focused suite: **132 passed and 401 subtests passed**, with one pytest/AnyIO deprecation warning. Everlight ITR8105 and ITR8402-A datasheet supplier downloads returned HTTP 403 during research; seek accessible manufacturer drawings before assigning geometry or pins. Continue all open reviews and preserve pending approvals and shared packaging.

---

# Previous checkpoint: vector package-drawing follow-up

Live queue remains **163 complete, 6 pilot_complete, 408 blocked, 101 open**. Visually inspected previously text-inaccessible vector drawings for TI TPS60110PWPR and onsemi 74LCX16374MTDX. TI PWP drawing establishes body 6.40-6.60 x 4.30-4.50 mm and 0.65 mm pitch; corrected TPS60110 nominal body to 6.5 x 4.4 mm in generator and records. It also gives thermal-pad limits and example lands and stencil; the installed HTSSOP candidate's lands, mask opening and end silkscreen differ and need evaluation. onsemi case 1201-01 drawing gives 12.50 x 6.10 mm basic body, 0.5 mm pitch and recommended 1.00 x 0.32 mm lands on 7.45 mm centres; installed TSSOP candidate has 1.475 x 0.30 mm lands on 7.425 mm centres and its end silk enters the possible protrusion envelope. Both retain documented actionable symbol, land and clearance blockers; source/working evidence and queue/guide were updated and manifests rebuilt with no assets. Cache-wide search found no text-indexed DL0048 drawing; TI product page independently confirms SN74LVCH16245ADLR is DL0048A, but the full drawing remains to be obtained. Guide matches all 408 blocked IDs. Focused suite: **130 passed and 401 subtests passed**, with one pytest deprecation warning. Continue all open reviews, preserve pending approvals and leave shared packaging untouched.

---

# Previous checkpoint: 48-pin logic devices

Live queue: **163 complete, 6 pilot_complete, 408 blocked, 101 open**. Reviewed TI SN74ABT162244DLRG4, SN74LVCH16245ADLR, SN74LVTH16245ADLR and onsemi 74LCX16374MTDX using cached manufacturer datasheets; added their 48 numbered pins to generator and source/working records. Corrected nominal body dimensions for SN74LVCH16245A DL SSOP (15.88 x 7.49 mm) and onsemi 74LCX16374 TSSOP (12.5 x 6.1 mm). TI cached sheets do not provide the exact DL package drawing; do not use their DGG drawings as DL evidence. Installed 74xx:MC74LCX16245DT is a cross-vendor 16245 candidate with different channel naming and TSSOP default, requiring full functional, electrical-type and pin mapping review and a separately verified SSOP footprint. onsemi datasheet lists the exact MTDX part as discontinued; confirm procurement status. The case 1201 drawing is image-only in the cached PDF. Guards disable fallback, originals are archived under `tmp/terra_cad/open_clearance_originals`, and regenerated manifests need review with no assets. Guide matches all 408 blocked IDs. Focused suite: **130 passed and 401 subtests passed**, with one pytest deprecation warning. Continue all open reviews, preserve pending policy approvals and leave shared packaging untouched.

---

# Previous checkpoint: TI power IC review

Live queue: **163 complete, 6 pilot_complete, 404 blocked, 105 open**. Reviewed TI BQ24070RHLR, TPS5430DDAR, TPS62000DGSR, TPS62067DSGR and TPS60110PWPR using cached manufacturer datasheets. Added datasheet perimeter pin names to the source generator and source/working records; corrected nominal body dimensions for the first four. TPS62067 pin 6 is the variant-specific power-good output; the shared diagram uses MODE for the other variant. BQ24070 thermal pad must share VSS potential, TPS5430 DAP must connect to GND, and TPS62067 and TPS60110 PowerPADs require documented ground treatment and soldering. Exact symbol, land, exposed-pad mapping, paste and clearance checks remain as described in the blocked guide; TPS60110 package drawing is image-only in the cached PDF and its placeholder body dimensions remain unverified. Guards disable fallback, originals are archived under `tmp/terra_cad/open_clearance_originals`, and regenerated manifests need review with no assets. Guide matches all 404 blocked IDs. Focused suite: **125 passed and 401 subtests passed**, with one pytest deprecation warning. Continue all open reviews and preserve pending policy approvals and shared packaging.

---

# Previous checkpoint: VIPer DIP power converters

Live queue: **163 complete, 6 pilot_complete, 399 blocked, 110 open**. ST VIPER12ADIP-E and VIPER22ADIP-E datasheets p6 show pins 1-2 SOURCE, 3 FB, 4 VDD and 5-8 DRAIN; added generator and source/working pin names. Their DIP-8 p17 mechanical drawings specify a nominal 9.27 x 6.35 mm body, correcting 10 x 5 mm placeholders, with 10.16 x 7.11 mm maximum body. Installed DIP-8 side silk lies inside the maximum body; verify compatible clearance, lead forming and finished-hole fit, board-specific high-voltage clearances and symbol electrical types. VIPer22 has an exact installed symbol; no exact VIPer12 symbol was found. Guards disable fallback, originals are archived under `tmp/terra_cad/open_clearance_originals`, and rebuilt manifests need review without assets. Guide matches all 399 blocked IDs. Focused suite: **114 passed and 401 subtests passed**, with one pytest deprecation warning. Continue all open reviews and preserve pending policy approvals and shared packaging.

---

# Previous checkpoint: SOT regulators and MCP1700 pin correction

Live queue: **163 complete, 6 pilot_complete, 397 blocked, 112 open**. Microchip MCP1700 DS20001826F table 3-1 establishes SOT-23 pins 1 GND, 2 VOUT, 3 VIN; corrected the previously wrong generator and source/working records. Body nominal corrected to 2.90 x 1.30 mm. Its existing display illustration is unverified and the separate display recipe's old metadata guard will need review. TI TPS613222A DBV pins are 1 SW, 2 GND, 3 NC, 4 VOUT, 5 NC; Richtek fixed RT9080 pins are 1 VIN, 2 GND, 3 EN, 4 NC, 5 VOUT; both are now recorded in the source generator and records. All three require exact identity and symbol checks where relevant and a footprint with verified maximum body/protrusion clearance and compatible lands. Guards disable fallback, originals are archived under `tmp/terra_cad/open_clearance_originals`, and rebuilt manifests need review without assets. Manufacturer PDFs cached as `tmp/terra_cad/sheets/mcp1700.pdf`, `rt9080.pdf`, and `ti_tps613222a.pdf`. Guide matches all 397 blocked IDs. Focused suite: **109 passed and 401 subtests passed**, with one pytest deprecation warning. Continue all open reviews and preserve pending policy approvals and shared packaging.

---

# Previous checkpoint: WCH CH343 and CoreChips USB hub reviews

Live queue: **163 complete, 6 pilot_complete, 394 blocked, 115 open**. WCH CH343G source generator and records now use the manufacturer pin names, including the DTR#/TNOW multifunction pin; the generic package guide supports a nominal 10.0 x 3.9 mm body, while exact tolerances, lands and candidate clearance need verification. CH343P manufacturer exposed ground is pin 0 while official KiCad symbol and footprint use 17; verify explicit mapping and exact lands and paste before selection. CoreChips SL2.1A pinout is documented, but the installed SOIC-16 silk reaches maximum body length and no exact official symbol was found. All three have regeneration guards and fallback disabled, prior records and assets archived under `tmp/terra_cad/open_clearance_originals`, and rebuilt manifests need review with no assets. Existing CH343G display geometry and `ic_dimensions_mm` are unverified. Guide matches all 394 blocked IDs. Focused suite: **102 passed and 401 subtests passed**, with one pytest deprecation warning. Continue all open reviews, respecting pending policy approvals and leaving shared packaging untouched.

---

# Previous checkpoint: Jing USB-A connector reviews

Live queue: **163 complete, 6 pilot_complete, 391 blocked, 118 open**. The six Jing USB-A rows have part-specific actionable blockers and regeneration guards. The installed Connfly DS1095 matches the 901 connector's nominal contact and shell-hole centres, but numbering, finished holes and body and mating clearance remain to be checked. The two 902 connectors specify 14.00 mm shell-hole spacing versus the candidate's 13.14 mm. The 903 drawing lacks a complete PCB pattern and the stacked 907 needs full shell-hole and port-to-row mapping. The 912 SMT part needs a compatible slot and land pattern. Existing SVGs are unverified. Original records and KiCad assets are archived in `tmp/terra_cad/open_clearance_originals`, and regenerated manifests need review without assets. Focused suite: **97 passed and 401 subtests passed**, with one pytest deprecation warning. Continue remaining open reviews, respecting pending policy approvals and leaving shared packaging untouched.

---

# Previous checkpoint: BOOMELE PH connector reviews

Live queue: **163 complete, 6 pilot_complete, 385 blocked, 124 open**. The five BOOMELE PH connector reviews now have part-specific blockers and regeneration guards: drawings do not establish pin-one orientation, and the PH-2A drawing's 0.8 +0.1/-0 mm hole recommendation exceeds the installed JST candidate's 0.75 mm nominal drill. Its drawing names a different supplier, so its applicability also needs confirmation. Other rows need exact drawing applicability, finished-hole and mating fit. Existing source and working records and KiCad assets are archived under `tmp/terra_cad/open_clearance_originals`; rebuilt manifests need review without assets. Focused tests: **91 passed and 401 subtests passed**, with one pytest deprecation warning. Continue remaining open families, respecting pending policy approvals and leaving shared packaging untouched.

---

# Previous checkpoint: USB-C metadata and review guards

Live queue: **163 complete, 6 pilot_complete, 380 blocked, 129 open**. The unidentified generic 12-pin USB-C had inherited HRO dimensions and 16-contact metadata; removed them, disabled fallback and blocked it pending an exact orderable part, drawing, pin mapping and PCB geometry. SHOU HAN 2MD(073) now retains only connector dimensions supported by its p6 drawing (8.94 x 7.35 x 3.16 mm, 16 named contacts, 12 PCB lands and four shell mounts), with an explicit regeneration guard. The old HRO `pcb_pad_length: 1.5` claim was removed as unverified. Originals and old KiCad assets are archived under `tmp/terra_cad/usb_c_pre_metadata_fix`; generic and SHOU manifests rebuild needing review with no assets. Existing display illustrations remain unverified. The blocker guide matches all 380 blocked IDs. Focused tests: **85 passed and 401 subtests passed**, with one pytest deprecation warning. Continue open reviews; preserve pending approval restrictions and shared packaging.

---

# Previous checkpoint: Jing USB-A dimension inheritance

Live queue: **163 complete, 6 pilot_complete, 379 blocked, 130 open**. Restricted the 912-series USB-A and HRO USB-C SVG dimension defaults to their exact identities. Five Jing USB-A through-hole parts now have part-specific nominal plan dimensions and contact counts in the connector extras, source and working records; the stacked 907 part has eight contacts. Original YAML is archived in `tmp/terra_cad/usb_a_pre_dimension_fix`. Those five reviews remain open: the saved drawings and rendered SVGs still require individual CAD and visual verification. Generic 12-pin USB-C and Shou Han records still contain HRO-derived explicit metadata and need correction. Focused tests, including regeneration and USB diagram regressions: **82 passed and 401 subtests passed**, with one pytest deprecation warning. Preserve pending policy approvals and shared packaging.

---

# Previous checkpoint: USB connector research

Live queue: **163 complete, 6 pilot_complete, 379 blocked, 130 open**. An alternative official GCT USB4105 footprint matches the HRO USB-C contact-land arrangement and rear slots more closely than the HRO-named footprint, but its PCB-edge marker is offset approximately 0.49 mm from the HRO drawing and its 3D model represents the GCT part. The HRO blocker and guide now identify this candidate and the remaining checks. Jing USB-A manufacturer drawings and candidates are summarized in `kicad_agents/component_records/JING_USB_A_CAD_RESEARCH.md`; five non-912-series records have inherited the 912-series dimensions, including the eight-contact stacked socket. `working_oomp_populate_svg.py` currently applies the 912 data to every USB-A connector. Fix the part-specific path and affected records with drawing evidence; inspect the analogous USB-C default. No new USB-A master has been selected. Previous focused suite: **78 passed and 401 subtests passed**, with one pytest deprecation warning. Preserve pending policy approvals and shared packaging.

---

# Previous checkpoint: HRO USB-C footprint fit

Live queue: **163 complete, 6 pilot_complete, 379 blocked, 130 open**. The HRO TYPE-C-31-M-12 manufacturer drawing identifies 16 contact names, 12 PCB lands, four shell slots, locating holes and a PCB edge. The exact installed HRO footprint has matching contact labels but its rear slot is 0.60 x 1.20 mm versus the drawing's 0.60 x 1.40 mm recommendation. Its lands also differ in size and position relative to the locating holes; resolve assembly fit and verify shell mapping, paired power/ground contacts, symbol-to-pad agreement and mating clearance before release. Generator guard is in place, fallback disabled, originals archived and the rebuilt manifest needs review without assets. Focused tests: **78 passed and 401 subtests passed**, with one pytest deprecation warning. Preserve pending policy approvals and shared packaging.

---

# Previous checkpoint: Kangnex right-angle terminal blocks

Live queue: **163 complete, 6 pilot_complete, 378 blocked, 131 open**. Kangnex customer drawings for WJ15EDGRC-3.81-04P-14-00A and WJ2EDGRC-5.08-02P-14-00A specify nominal bodies 16.12 x 7.25 x 9.20 mm and 12.06 x 8.30 x 12.20 mm, respectively, correcting the prior 10 x 5 mm placeholders in generator, source and working metadata. Their PCB drawings specify 1.40 and 1.60 mm holes. Verify tolerances, numbering, matching official footprints and mating clearance. Both records are guarded, fallback disabled, originals archived and rebuilt manifests need review with no assets. Guide matches all 378 blocked IDs. Focused tests: **77 passed and 401 subtests passed**, with one pytest deprecation warning. Preserve pending policy approvals and shared packaging.

---

# Previous checkpoint: BOOMELE XH reviews

Live queue: **163 complete, 6 pilot_complete, 376 blocked, 133 open**. BOOMELE XH-nA drawing lists XH-3A, XH-5A and XH-6A at 2.50 +/- 0.05 mm pitch with 0.63 mm square tails, 1.0 +0.1/-0 mm example holes and toleranced body dimensions. The available similarly named JST footprints have 0.95 mm nominal drills, and the BOOMELE drawing does not establish pin-one orientation. Verify finished-hole fit, toleranced lead positions, cross-vendor geometry, contact numbering and mating clearances before selecting masters. All three are guarded, fallback disabled, originals archived and manifests rebuilt needing review without assets. Guide matches all 376 blocked IDs. Focused tests: **75 passed and 401 subtests passed**, with one pytest deprecation warning. Preserve pending policy approvals and shared packaging.

---

# Previous checkpoint: JST SH BM16B review

Live queue: **163 complete, 6 pilot_complete, 373 blocked, 136 open**. JST SH eSH.pdf pp1,3 documents BM16B-SRSS-TB as a 16-circuit 1.0 mm pitch top-entry connector, with a 15 mm contact span, 18 mm nominal body and reference PCB layout. Installed KiCad has a BM15B footprint but no BM16B master; verify the 16-contact footprint, pin numbering, mounting pads and clearances before release. A cached LCSC search identifies a different 1.25 mm GHDS connector and is now explicitly rejected regardless of enrichment order. The source and working records are guarded, fallback disabled, originals archived, and rebuilt manifest needs review without assets. Guide matches all 373 blocked IDs. Focused tests: **71 passed and 401 subtests passed**, with one pytest deprecation warning. Continue open reviews; preserve pending policy approvals and shared packaging.

---

# Previous checkpoint: BOOMELE PH research

Queue remains **163 complete, 6 pilot_complete, 372 blocked, 137 open**. The shared PH-3A local document explicitly lists PH-5A and PH-6AW; its use for these rows is intentional. The PH-4A drawing gives toleranced tails, pitch and example holes, but the drawings reviewed do not clearly establish pin-one orientation. Existing JST PH vertical footprints have 0.75 mm nominal holes and need cross-vendor mechanical and numbered-orientation verification. Individual PH-5A/PH-6AW distributor document URLs returned HTTP 403. Details and next steps are in `kicad_agents/component_records/BOOMELE_PH_CONNECTOR_RESEARCH.md`. No selection or status changed. Pending policy approvals remain unresolved; continue other open reviews and leave shared packaging untouched.

---

# Previous checkpoint: SO-8 power MOSFET reviews

Live queue: **163 complete, 6 pilot_complete, 372 blocked, 137 open**. Reviewed IRF7413TRPBF, IRF7832TRPBF, IRF7404TRPBF and IRF7416TRPBF using cached International Rectifier datasheets j621-j624: each has source pins 1-3, gate 4 and drain 5-8, while the 5.00 mm maximum body and allowed 0.15 mm end protrusions exceed available clearance at the SOIC-8 end silk. Their example lands differ from the installed footprint; confirm the exact TR order suffix, symbol polarity and lands. AP4435GM single P-channel has the same maximum body/silkscreen issue and needs a verified numbered pin table. AP4953GM and FDS4935BZ are dual P-channel devices; their cached datasheets lack package drawings, and FDS4935BZ additionally shows gate-source ESD protection. Verify exact numbered dual-device symbols and obtain mechanical drawings. All seven have generator guards, fallback disabled, originals archived and rebuilt manifests need review with no assets. Guide matches all 372 blocked IDs. Focused seven-file suite: **69 passed and 401 subtests passed**, with one pytest deprecation warning. Continue remaining families; preserve pending policy approvals and shared packaging.

---

# Previous checkpoint: AP2112K and TL494CN package reviews

Live queue: **163 complete, 6 pilot_complete, 365 blocked, 144 open**. Diodes AP2112 DS39724 Rev 2-2 pp1,12,14 documents SOT25 pinout and AP2112K-3.3TRG1; the catalogue omits TRG1, and the selected SOT-23-5 end silk enters the 3.10 mm maximum body envelope. Confirm the exact order and select verified lands and clearances. TI TL494 SLVS074J pp3,23 identifies TL494CN and its PDIP pinout; Regulator_Controller:TL494 matches base pin labels but needs electrical-type review. TI drawing 4040049/E gives a 6.60 mm maximum package body width, crossing the official DIP-16_W7.62mm side silkscreen; verify alternate clearances and lead-to-hole fit. Both are guarded, fallback disabled, originals archived, and rebuilt manifests need review with no assets. For blocked TL431ACLP, Reference_Voltage:TL432PK has the documented 1 K, 2 A, 3 REF numbering and is a candidate pending electrical and functional checks; a compatible straight-lead footprint remains necessary. Guide matches all 365 blocked IDs. Focused seven-file suite: **68 passed and 394 subtests passed**, with one pytest deprecation warning. Continue all open reviews; preserve pending approval restrictions and shared packaging.

---

# Previous checkpoint: TI TL431ACLP and TL594CDR reviews

Live queue: **163 complete, 6 pilot_complete, 363 blocked, 146 open**. TI TL431 SLVS543S p4 assigns LP pins 1 cathode, 2 anode and 3 REF, but installed Reference_Voltage:TL431LP assigns 1 REF, 2 anode and 3 cathode; do not select it for this TI device without a verified remap. The straight-lead LP drawing gives 0.85 mm example holes versus 0.75 mm in installed TO-92_Inline; verify finished-hole fit, package clearance and a correct symbol. TI TL594 SLVS052J pp3,22 documents TL594CDR's 16-pin functions and SOIC D package; installed TL494 has matching base pin labels but requires functional and electrical-type review. The official SOIC-16 footprint silk touches D0016A maximum body before protrusions. Both are guarded with fallback disabled, previous records archived and regenerated manifests need review with no assets. The blocker guide matches all 363 blocked IDs. Focused seven-file suite: **67 passed and 392 subtests passed**, with one pytest deprecation warning. Continue all open reviews; do not assume pending custom-master or exception approvals and leave shared packaging untouched.

---

# Previous checkpoint: AP2127 and PCA9554 source corrections

Live queue: **163 complete, 6 pilot_complete, 361 blocked, 148 open**. Diodes AP2127 DS36478 Rev 7-2 pp2-3,14,18,22 identifies AP2127K-3.3TRG1 as a fixed-voltage SOT-23-5 with pin 4 NC, not adjustable feedback; corrected generator and both records. The attached source datasheet was for AP2128; archived it and replaced it with the exact AP2127 manufacturer PDF, also cached tmp/terra_cad/sheets/ap2127.pdf. Installed SOT-23-5 end silk inner edge 1.50 mm is inside the 1.55 mm maximum body half-length; verify a compatible footprint and lands. TI PCA9554 SCPS128D pp4,27,35-36 confirms the PW pinout and PWR package but the ID omits the full orderable suffix. Corrected supply names to GND/VCC in generator and records; TCA9554PW is a pin-compatible candidate pending electrical-type review. Selected TSSOP end silk lies within the possible maximum protrusion envelope; verify lands and clearance. Both generators guarded, fallback disabled, originals archived and rebuilt manifests need review without assets. Guide matches all 361 blocked IDs. Focused seven-file suite: **66 passed and 390 subtests passed**, with one pytest deprecation warning. Continue open reviews and preserve pending approvals and shared packaging.

---

# Previous checkpoint: TI CD4016B analog switch

Live queue: **163 complete, 6 pilot_complete, 359 blocked, 150 open**. No diode rows remain open; diode blockers remain documented. TI CD4016B SCHS026E pp2,14,19, cached tmp/terra_cad/sheets/cd4016bm.pdf, identifies CD4016BM96 as SOIC-14 D0014A and shows the four switch/control groups and power pins. Installed 4xxx:4016 matches the documented grouping with passive switch pins and input controls; the emitted symbol still needs checking. Selected SOIC-14 footprint end silkscreen inner edge touches the 8.75 mm maximum body length before the allowed 0.15 mm protrusion per end. Find a verified compatible footprint and confirm lands and tolerances. Generator guard in place, fallback disabled, originals archived under tmp/terra_cad/open_clearance_originals, rebuilt manifest needs review without assets. Guide matches all 359 blocked IDs. Focused seven-file suite: **64 passed and 390 subtests passed**, with one pytest deprecation warning. DG419 Vishay datasheet URL attempts returned 404; continue research. Preserve pending approvals and shared packaging.

---

# Previous checkpoint: WCH USB-to-serial reviews

Live queue: **163 complete, 6 pilot_complete, 358 blocked, 151 open**. WCH CH342 v1E pp2-3 identifies CH342F's 24 side contacts and exposed backplane pin 0 GND, optional but recommended; corrected generator and source/working pin records and removed the incorrect claim that the pad does not exist. The provisional display drawing still omits that pad and is not a verified footprint. An exact exposed-pad drawing, pin-0 compatible symbol and footprint and electrical-type checks remain necessary. WCH CH340 rev 2C p2 identifies CH340E's MSOP-10 0.5 mm pitch and its diagram labels pin 10 V3, but the table says NONE for MSOP V3; resolve the contradiction and obtain a full package and land drawing. Its provisional display has 0.6 mm pitch. Both records guarded, fallback disabled, prior files archived under tmp/terra_cad/open_clearance_originals, rebuilt manifests need review without assets. Blocker guide matches all 358 blocked IDs. Focused seven-file suite: **63 passed and 390 subtests passed**, with one pytest deprecation warning. Continue open reviews; preserve pending approvals and shared packaging.

---

# Previous checkpoint: ADS1219 TSSOP pinout correction

Live queue: **163 complete, 6 pilot_complete, 356 blocked, 153 open**. TI ADS1219 SBAS924A datasheet cached tmp/terra_cad/sheets/ti_ads1219.pdf PDF pp3,44 identifies exact ADS1219IPW and its PW 16-pin TSSOP mapping. Most catalogue pins were incorrect; source generator and source/working names corrected to the manufacturer table. The RTE QFN has a different mapping and a thermal pad, while PW has none. No exact installed official symbol was found. PDF pp49-50 PW0016A body and example land drawing specifies 5.1 mm maximum length plus 0.15 mm protrusion per side and 1.5 x 0.45 mm lands on 5.8 mm centre span; selected TSSOP-16 end silk inner edge 2.675 mm lies within the 2.700 mm possible half-envelope, and its lands differ. Generator guard added, fallback disabled, prior files archived under tmp/terra_cad/open_clearance_originals and rebuilt manifest needs review with no assets. Blocker guide matches all 356 blocked IDs. Focused seven-file suite: **62 passed and 390 subtests passed**, with one pytest deprecation warning. Continue open reviews; preserve pending approvals and shared packaging.

---

# Previous checkpoint: CY8CMBR3102 touch controller

Live queue: **163 complete, 6 pilot_complete, 355 blocked, 154 open**. Retrieved Infineon/Cypress datasheet 001-85330 Rev Q, cached tmp/terra_cad/sheets/cy8cmbr3102.pdf. PDF pp15,35 identify CY8CMBR3102-SX1I as the 8-SOIC option and provide the 8-pin map including pin 6 alternate functions and pin 7 boot reset requirement. Updated source generator and source/working pin names; the catalogue has no exact ordering suffix. PDF p37 drawing 51-85066-I gives 4.978 mm maximum body length; selected SOIC-8 end silk inner edge at 2.500 mm leaves only 0.011 mm beyond the maximum body half-length. Review adequate manufacturing clearance, lands and official symbol alternate-function representation; confirm the orderable part. Generator guard added, fallback disabled, prior files archived under tmp/terra_cad/open_clearance_originals, rebuilt manifest needs review with no assets. Blocker guide matches all 355 blocked IDs. Focused seven-file suite: **61 passed and 390 subtests passed**, with one pytest deprecation warning. Continue open reviews; preserve pending approvals and shared packaging.

---

# Previous checkpoint: MY1690X audio IC pin map and clearance

Live queue: **163 complete, 6 pilot_complete, 354 blocked, 155 open**. The SparkFun-hosted Shenzhen Maiyou MY1690X-16S V1.1 manual, cached tmp/terra_cad/sheets/my1690x.pdf, p3 gives the 16-pin map; the source generator and source/working records now replace numbered placeholders with these names, pending confirmation that the MY Semi legacy identity denotes this exact manufacturer and part. Page 12 gives a 10.30 mm maximum package length; selected SO-16 footprint end silk inner edge at 5.00 mm is within the 5.15 mm body half-length. A pin-compatible symbol, compatible footprint, land pattern and manufacturer relationship remain to be verified. Guard in place, fallback disabled, prior files archived under tmp/terra_cad/open_clearance_originals and rebuilt manifest needs review with no assets. Blocker guide matches all 354 blocked IDs. Focused seven-file suite: **60 passed and 390 subtests passed**, with one pytest deprecation warning. Continue open reviews; preserve pending approvals and shared packaging.

---

# Previous checkpoint: ESP-12S module identity and dimensional conflict

Live queue: **163 complete, 6 pilot_complete, 353 blocked, 156 open**. Retrieved the Elecrow-hosted Ai-Thinker ESP-12S manual at tmp/terra_cad/sheets/esp12s_elecrow.pdf. Pages 4,7-8 identify a Wi-Fi module based on ESP8266 and list its sixteen numbered signals, but catalogue identity says Espressif Wi-Fi/Bluetooth and does not establish the orderable module. Page 11's diagram shows 24 x 16 mm while its text says 16 x 17 mm and page 6 says 18 x 20 mm; page 12 shows a two-row land pattern and antenna layout guidance. Verify exact order-specific identity, package dimensions, pad orientation and antenna keepout; the installed ESP-12E footprint includes six extra end pads. Generator guard added, fallback disabled, prior files archived under tmp/terra_cad/open_clearance_originals and rebuilt manifest needs review with no assets. Research record and blocker guide updated; guide matches all 353 blocked IDs. Focused seven-file suite: **59 passed and 390 subtests passed**, with one pytest deprecation warning. Continue open reviews; preserve pending approvals and shared packaging.

---

# Previous checkpoint: Winbond UX flash package and symbol

Live queue: **163 complete, 6 pilot_complete, 352 blocked, 157 open**. Winbond W25Q16JV Rev D pp6,67,73, cached tmp/terra_cad/sheets/w25q16jv_robu.pdf, identifies W25Q16JVUXIQ and its eight-terminal 3 x 2 mm UX package. The diagram shows two rows of four 0.5 mm-pitch contacts and no center exposed pad, contrary to the former four-sided source drawing and W25Q32JVZP symbol with ninth pad. Generator and source/working drawing corrected; the eight-pin official W25Q16JVSS symbol matches the documented functions. An appropriate eight-terminal official footprint and land pattern are still needed. Generator guard applied, fallback disabled, prior files archived under tmp/terra_cad/open_clearance_originals and the rebuilt manifest needs review with no assets. Display research record updated; blocker guide matches all 352 blocked IDs. Focused seven-file suite: **58 passed and 390 subtests passed**, with one pytest deprecation warning. Continue open reviews and preserve pending approvals and shared packaging.

---

# Current checkpoint: ATtiny1604 pin correction and SOIC clearance

Live queue: **163 complete, 6 pilot_complete, 351 blocked, 158 open**. Microchip preliminary ATtiny804/1604 datasheet DS40002028A pp12,14 identifies ATtiny1604-SSNR and confirms 14-pin port mapping; old source had incorrect labels on pins 6-13. Generator and source/working records corrected, matching the official ATtiny1604-SS symbol. Datasheet p531 drawing TU Rev D gives 8.75 mm maximum body length excluding 0.15 mm end protrusions; installed SOIC-14 end silk inner edge 4.375 mm touches the maximum body before protrusions. The footprint is guarded, fallback disabled, prior files archived under tmp/terra_cad/open_clearance_originals and the rebuilt manifest needs review with no assets. Also obtained Microchip preliminary ATtiny204/404 PDF DS50002687A, confirming its recorded pin corrections and the same SVQ package envelope; 404 blocker evidence and manifest updated. Blocker guide matches all 351 blocked IDs. Focused seven-file suite: **57 passed and 390 subtests passed**, with one pytest deprecation warning. Continue open reviews and preserve pending approvals and shared packaging.

---

# Current checkpoint: ATtiny404 pin correction and SOIC clearance

Live queue: **163 complete, 6 pilot_complete, 350 blocked, 159 open**. Microchip online ordering information identifies ATtiny404-SSNR as 14-pin SOIC; its online pin diagram maps 10 PA0, 11 PA1, 12 PA2, 13 PA3, contrary to the old reversed source records. Generator and source/working records corrected; official ATtiny404-SS symbol agrees on port numbering. The online documentation advises checking the current device PDF, which remains to be obtained. Microchip SL drawing C04-065-SL Rev D allows 0.15 mm end protrusion beyond 8.65 mm basic body length; installed SOIC-14 end silk inner edge 4.375 mm does not clear the potential 4.475 mm half-envelope. Known footprint guarded, fallback disabled, prior files archived under tmp/terra_cad/open_clearance_originals and rebuilt manifest needs review with no assets. The blocker guide matches all 350 blocked IDs. Focused seven-file suite: **57 passed and 386 subtests passed**, with one pytest deprecation warning. Continue open reviews and preserve pending approvals and shared packaging.

---

# Current checkpoint: Huaneng buzzer drawing review

Live queue: **163 complete, 6 pilot_complete, 349 blocked, 160 open**. Huaneng HND-2310B and HND-2319 cached manufacturer drawings give nominal 15 mm lead pitch and 0.8 mm leads but do not unambiguously establish physical polarity; HND-2319 also has 23 and 23.8 mm diameter figures that need reconciliation. The HND-3015B specification's mechanical drawing is labelled HND-3015A and depicts a wire-lead flanged unit, so obtain the B drawing and determine mounting applicability. Generator review guards are in place, source and working fallback disabled, prior files archived under tmp/terra_cad/open_clearance_originals and rebuilt manifests need review with no assets. The blocker guide matches all 349 blocked IDs. Focused seven-file suite: **55 passed and 384 subtests passed**, with one pytest deprecation warning. Continue open reviews and research; do not assume pending approvals. Preserve shared packaging.

---

# Previous checkpoint: capacitor procurement and package identity

Live queue: **163 complete, 6 pilot_complete, 346 blocked, 163 open**. The 4.7 uF 3216 A-case tantalum record links Xiangyee CA45-B016K476T / C6387914, which the supplier lists as 47 uF 3528 B case; resolve procurement rather than silently substituting the existing illustrative AVX example. Three other electrolytic entries lack exact manufacturer and part number, so mounting style, polarity and lead or pad geometry remain unverified; the 680 uF record also has 10 x 5 mm placeholder dimensions conflicting with its 8 mm legacy ID. Generator identity guards and disabled fallback protect all four; previous files are archived under tmp/terra_cad/open_clearance_originals and rebuilt manifests need review with no assets. The blocker guide matches all 346 blocked IDs. Focused seven-file suite: **54 passed and 381 subtests passed**, with one pytest deprecation warning. Continue open reviews and research; do not assume pending approvals. Preserve shared packaging.

---

# Previous checkpoint: TI interface clearance and identity

Live queue: **163 complete, 6 pilot_complete, 342 blocked, 167 open**. Five TI interface ICs (SN75189ADR, AM26LS31CDR, AM26LS32ACDR, SN65LVDS32DR and DS90LV032ATMX/NOPB) use D0014A or D0016A packages whose maximum body lengths touch the respective installed SOIC footprint end silkscreen before permitted mold protrusions. Exact candidates are guarded for both solder fields; source and working fallback are disabled, previous files archived under tmp/terra_cad/open_clearance_originals, and rebuilt manifests need review with no assets. SN65LVDS32DR is a quad LVDS receiver according to TI, but its legacy ID and generator call it a driver; resolve that catalogue identity before release. Verify pinouts and compatible footprints for all five. The blocker guide matches all 342 blocked IDs. Focused seven-file suite: **53 passed and 378 subtests passed**, with one pytest deprecation warning. Continue open reviews and research; do not assume pending approvals. Preserve shared packaging.

---

# Previous checkpoint: RS-232 SOIC-16 clearance

Live queue: **163 complete, 6 pilot_complete, 337 blocked, 172 open**. Analog Devices ADM202EARNZ-REEL and ST ST202CDR, ST202ECDR, ST232CDR and ST232EBDR manufacturer drawings identify narrow SOIC-16 packages with maximum body length 10.0 mm; the installed SOIC-16_3.9x9.9mm_P1.27mm candidate end silk touches that envelope. Both solder fields are guarded against the candidate. Source and working fallback are disabled, previous files archived under tmp/terra_cad/open_clearance_originals, and regenerated manifests need review with no assets. Independently verify symbols and pinouts and find a compatible footprint. The blocker guide matches all 337 blocked IDs. Focused seven-file suite: **52 passed and 368 subtests passed**, with one pytest deprecation warning. Continue open reviews and research; do not assume pending approvals. Preserve shared packaging.

---

# Previous checkpoint: TI SOIC-8 and SOT-23-5 clearance

Live queue: **163 complete, 6 pilot_complete, 332 blocked, 177 open**. SN75453BDR, SN75451BDR and TL7705BIDR use TI D0008A packages whose maximum bodies reach the selected SOIC-8 end silk; TPS76318DBVR, TPS76333DBVR, TPS79318DBVR, TPS793285DBVR and TPS79330DBVR use DBV0005A packages whose maximum bodies cross the selected SOT-23-5 end silk. Both manufacturer drawings also permit mold protrusions. Exact candidate selections are guarded for both solder fields; fallback is disabled, prior files archived under tmp/terra_cad/open_clearance_originals, and rebuilt manifests need review with no assets. Verify symbols, pinouts, lands and replacement clearances before release. The blocker guide matches all 332 blocked IDs. Focused seven-file suite: **51 passed and 358 subtests passed**, with one AnyIO deprecation warning. Continue open reviews and research; do not assume pending approvals. Preserve shared packaging.

---

# Previous checkpoint: Xinglight 1010 LED

Live queue: **163 complete, 6 pilot_complete, 324 blocked, 185 open**. The exact C5349953 listing links Xinglight XL-1010RGBC-WS2812B datasheet p11, cached tmp/terra_cad/sheets/xinglight_1010.pdf, which gives pins 1 DOUT, 2 VDD, 3 GND and 4 DIN. The generator and source/working records were corrected from the Worldsemi pin assignment; confirm that the listing's XL-1010RGBC-2812B and the datasheet's WS suffix identify the same part before release. The official WS2812B symbol has swapped pins 1/2, and the superficially similar EC15 footprint differs in pad geometry and body; exact candidates are guarded, fallback is disabled and rebuilt manifest needs review with no assets. Prior files are archived under tmp/terra_cad/open_clearance_originals. The blocker guide matches all 324 blocked IDs. Focused seven-file suite: **50 passed and 342 subtests passed**, with one AnyIO deprecation warning. Continue open reviews and research; do not assume pending approvals. Preserve shared packaging.

---

# Previous checkpoint: SK6812SIDE-A side-emitting LED

Live queue: **163 complete, 6 pilot_complete, 323 blocked, 186 open**. OPSCO SK6812SIDE-A-012 Rev B/2 pp4-5 confirms the existing source pin functions and a 4.0 x 2.0 x 1.6 mm body. Its recommended lands are unequal and include stepped outer pads; the installed Xinglight 4020 footprint instead has identical pads on uniform 0.85 mm pitch. Verify the exact internal suffix, land compatibility, maximum body clearance, orientation and side-emission board clearance, and find a matching symbol. The candidate is guarded for both solder fields, fallback is disabled, prior files are archived under tmp/terra_cad/open_clearance_originals and the rebuilt manifest needs review with no assets. The blocker guide matches all 323 blocked IDs. Focused seven-file suite: **48 passed and 339 subtests passed**, with one AnyIO deprecation warning. Continue open reviews and research; no pending approval has been assumed. Preserve shared packaging.

---

# Previous checkpoint: SK6812MINI-E reverse-mount LED

Live queue: **163 complete, 6 pilot_complete, 322 blocked, 187 open**. The OPSCO SK6812MINI-E-012 Rev B/1 drawing pp4-5 specifies pins 1 GND, 2 DIN, 3 VDD and 4 DOUT; the LED source generator and this part's source and working records were corrected from the former WS2812B pinout. Confirm the internal -012 code applies to the ordered part. The official reverse-mount footprint's 1.35 x 0.82 mm lands differ from the drawing's recommended 1.8 x 0.82 mm lands; verify their compatibility and the cutout and manufacturing tolerances before release. The selection is guarded for both solder fields; fallback is disabled, previous files are archived under tmp/terra_cad/open_clearance_originals and the rebuilt manifest needs review with no assets. The blocker guide matches all 322 blocked IDs. Focused seven-file suite: **47 passed and 337 subtests passed**, with one AnyIO deprecation warning. Continue the open queue and research; do not assume approval of custom masters or broader non-PCB exceptions. Preserve shared packaging.

---

# Previous checkpoint: Hongfa relays

Live queue: **163 complete, 6 pilot_complete, 321 blocked, 188 open**. Six previously open relay entries have manufacturer or catalogue evidence and actionable follow-up recorded in the queue and blocker guide. HFD23 and JZC-33F have superficially similar official footprints, but hole, clearance, exact suffix or pin-mapping evidence is insufficient; HF32F, HF49FD and JZC-32F still need verified compatible masters and mapping; JQX-105F-1 needs its exact board drawing. No relay was marked complete. Previous relay assets are archived under tmp/terra_cad/open_clearance_originals, source and working fallback are disabled, and rebuilt manifests need review with no assets. The blocker guide matches all 321 blocked IDs. Focused seven-file suite: **45 passed and 335 subtests passed**, with one AnyIO deprecation warning; six new cases check that blocked relay builds emit no fallback assets. Continue open reviews and revisit blockers with evidence; no pending approvals have been assumed. Preserve shared packaging.

---

# Previous checkpoint: Everlight phototransistors

Live queue: **163 complete, 6 pilot_complete, 315 blocked, 194 open**. Everlight PT204-6B and PT333-3B manufacturer drawings identify emitter lead 1 and collector 2. The generic phototransistor symbol has the opposite numbering, and the candidate 3 mm and 5 mm LED footprints have silkscreen within the maximum package flange. PT333-3B maximum square lead diagonal also exceeds the candidate 0.9 mm nominal drill. The known footprints are guarded; previous assets are archived under tmp/terra_cad/open_clearance_originals, fallback is disabled, and regenerated manifests need review with no assets. Queue and blocker guide match all 315 blocked IDs. The focused seven-file suite passed **39 tests and 335 subtests**, with one AnyIO deprecation warning. Continue remaining reviews; preserve pending approvals and shared packaging.

---

# Current checkpoint: APDS-9960 and TCRT5000L optical sensors

Live queue: **163 complete, 6 pilot_complete, 313 blocked, 196 open**. Broadcom APDS-9960 manufacturer pinout and suggested pads match the official symbol and footprint, but the footprint silk crosses the maximum body width. Vishay TCRT5000L's manufacturer top-view board pattern matches the nominal pin and locating-hole layout of the official footprint, but its silk reaches the maximum body width; finished-hole fit and a pin-compatible symbol also require verification. Both known footprints are guarded and previous assets are archived under tmp/terra_cad/open_clearance_originals. Fallback remains disabled, regenerated manifests need review with no assets, and the blocker guide matches all 313 blocked IDs. The focused seven-file suite passed **39 tests and 331 subtests**, with one AnyIO deprecation warning. Continue remaining reviews; preserve pending approvals and shared packaging.

---

# Current checkpoint: LSM9DS1 IMU

Live queue: **163 complete, 6 pilot_complete, 311 blocked, 198 open**. ST LSM9DS1 datasheet Rev 3 confirms LSM9DS1TR, 24 pins, and the 3.5 x 3 mm LGA. The official symbol assigns pins 5 and 6 output-only electrical types even though they also serve as I2C address inputs, and reserved pins 14-18 must connect to ground. The official 24-pad footprint matches the package layout, but the datasheet points to separate land-pattern guidance that still needs verification. The known symbol is guarded, prior assets are archived under tmp/terra_cad/open_clearance_originals, fallback is disabled and the regenerated manifest needs review with no assets. The blocker guide matches all 311 blocked IDs. The focused seven-file suite passed **39 tests and 327 subtests**, with one AnyIO deprecation warning. Continue remaining reviews and preserve pending approvals and shared packaging.

---

# Current checkpoint: BMP388 pressure sensor

Live queue: **163 complete, 6 pilot_complete, 310 blocked, 199 open**. Bosch BMP388 datasheet rev. 1.7 pp46,49 identifies its ten pin functions and suggests the package bottom pattern for PCB lands. The installed ST HLGA-10 and Rohm MLGA-10 candidates use different land sizes or pitch and are not established as equivalent. The LPS22HH symbol pin functions match but its SDA/SA0 labels omit SPI roles; verify an accurate symbol covering the device functions. Both footprint candidates are guarded, prior files archived under tmp/terra_cad/open_clearance_originals, fallback disabled, and regenerated manifest needs review with no assets. Exact details are in the queue and blocker guide, which matches all 310 blocked IDs. Focused seven-file suite passed **39 tests and 326 subtests**, with one AnyIO deprecation warning. Continue the open queue and preserve pending approvals and shared packaging.

---

# Current checkpoint: ADXL345 accelerometer

Live queue: **163 complete, 6 pilot_complete, 309 blocked, 200 open**. Analog Devices ADXL345 Rev. G pp6,35-36 supplies pin functions, the CC-14-1 package drawing and recommended lands. Installed ADXL343 symbol pin numbers and functions match, but the candidate official LGA footprint uses 0.95 x 0.60 mm side pads at x +/-1.00 mm instead of the recommended 1.145 x 0.55 mm side lands (3.34 mm outer span, 1.05 mm inner gap). Its 3 x 5 mm body dimensions are basic, so establish the maximum envelope as well. A verified compatible footprint or documented review of the land differences is required. Exact evidence is in the queue and blocker guide; the known footprint is guarded, previous files archived under tmp/terra_cad/open_clearance_originals, fallback disabled, and regenerated manifest needs review with no assets. The guide matches all 309 blocked IDs. Focused seven-file suite passed **39 tests and 322 subtests**, with one AnyIO deprecation warning. Continue open reviews; preserve pending approvals and shared packaging.

---

# Current checkpoint: Bourns TC33X trimmers

Live queue: **163 complete, 6 pilot_complete, 308 blocked, 201 open**. Bourns TC33X-2-103E and TC33X-2-105E are surface-mount trimmers despite legacy through-hole IDs. Manufacturer datasheet page 1 identifies pin 2 as wiper and provides a land pattern; the candidate official TC33X footprint matches the recommended lands but its silkscreen crosses the maximum 3.3 mm body envelope using the drawing's general +/-0.3 mm tolerance. Both parts require a verified footprint with adequate clearance. The known selection is guarded for both solder variants, previous files are archived under tmp/terra_cad/open_clearance_originals, fallback is disabled and rebuilt manifests need review with no assets. The blocker guide matches all 308 blocked IDs. The focused seven-file suite passed **39 tests and 320 subtests**, with one AnyIO deprecation warning. Continue open reviews and research; preserve pending approvals and shared packaging.

---

# Current checkpoint: Nexperia TSSOP and JCET regulators

Live queue: **163 complete, 6 pilot_complete, 306 blocked, 203 open**. Five Nexperia TSSOP logic parts were checked against their exact manufacturer package drawings; their candidate footprints do not establish clearance for the maximum body and permitted protrusions. JCET CJ78L05 is blocked on SOT-89 maximum body versus silk, and CJ431-TA on TO-92 maximum lead diagonal versus the candidate finished hole. Exact evidence, follow-up and IDs are in the queue and blocker guide. Known selections are guarded, previous files are archived under tmp/terra_cad/open_clearance_originals, fallback is disabled and rebuilt manifests need review with no assets. Focused six-file suite passed **33 tests and 316 subtests**, with one AnyIO deprecation warning. Continue open reviews and research; no project-specific masters or broader non-PCB exceptions were approved. Preserve shared packaging.

---

# Current checkpoint: Toshiba and SG3525 reviews

Live queue: **163 complete, 6 pilot_complete, 299 blocked, 210 open**. Toshiba TC7S14FU,LF is blocked because the manufacturer maximum SSOP5-P-0.65A body extends into the candidate SOT-353 silkscreen. onsemi SG3525ANG is blocked because the installed SG3525 symbol represents the internally generated pin 16 reference output as a power input. Both known candidates have exact generator guards, the previously generated files are archived under tmp/terra_cad/open_clearance_originals, fallback is disabled and the rebuilt manifests need review with no assets. The queue and blocker guide contain all evidence and next steps; the guide matches all 299 blocked IDs. The focused six-file suite passed **32 tests and 300 subtests**, with one AnyIO deprecation warning. Continue all remaining reviews and preserve pending approvals and shared packaging.

---

# Current checkpoint: interface and logic clearance

Live queue: **163 complete, 6 pilot_complete, 297 blocked, 212 open**. Seven previously open parts are blocked on manufacturer maximum body versus the existing footprint silkscreen: NXP TJA1040T/CM,118, TJA1050T/CM,118 and TJA1020T/CM,118; TI SN75176BDR and SN65HVD3082EDR; Toshiba TC7SU04F,LF and TC7S32F. TC7S32F also needs an exact order suffix. Their exact evidence and next steps are in the queue and blocker guide. Their previous files are archived under tmp/terra_cad/open_clearance_originals; the known selections are guarded, generated manifests are needs_review with zero assets, and fallback is disabled. The blocker guide matches all 297 blocked IDs. The focused six-file suite passed **31 tests and 297 subtests**, with one AnyIO deprecation warning. Continue the remaining open reviews; no pending approval was assumed and shared packaging was untouched.

---

# Current checkpoint: BPW34FS photodiode

Live queue: **163 complete, 6 pilot_complete, 290 blocked, 219 open**. The Siemens BPW34FS photodiode was matched against the manufacturer drawing and official KiCad photodiode symbol and footprint, regenerated, compared pin/pad assignments, and passed library_current. The datasheet drawing does not provide a recommended land pattern; the official footprint was checked against its lead and body dimensions. The source generator now corrects the catalogue's 10 x 5 mm dimensions to the manufacturer's maximum 4.5 x 4.0 x 1.2 mm body. The focused six-file suite passed **30 tests and 283 subtests**, with one AnyIO deprecation warning. No pending approval was assumed; continue reviewing the open queue and preserve shared packaging.

---

# Current checkpoint: Exar SOIC envelope evidence

Live queue: **162 complete, 6 pilot_complete, 290 blocked, 220 open**. The remaining reviewed SOIC-8 selection, SP3485EN-L/TR, was withdrawn pending a maximum package envelope: its Exar drawing lists 4.90 mm basic length without an explicit maximum or protrusion limit. The previous assets are archived and a generator guard prevents reselecting the footprint until verified. Continue the open families and investigate applicable manufacturer or JEDEC tolerances. Focused suite passed 29 tests and 282 subtests, with one AnyIO deprecation warning. Preserve pending approvals and shared packaging.

---

# Current checkpoint: ST SOIC-8 maximum body audit

Live queue: **163 complete, 6 pilot_complete, 289 blocked, 220 open**. Six ST SOIC completions were withdrawn because the maximum package length reaches the selected end silkscreen. Prior assets are archived; exact selections guarded. One remaining completion using this footprint, MaxLinear SP3485EN-L/TR, needs package-tolerance review: Exar drawing cached at tmp/terra_cad/sheets/j69.pdf page 8 gives 4.90 mm basic length without an explicit maximum in its dimension table; establish the maximum body envelope before considering it verified. Focused suite passed 28 tests and 283 subtests with one AnyIO deprecation warning. Preserve pending approvals and shared packaging.

---

# Current checkpoint: Microchip SOIC mould protrusion audit

Live queue: **169 complete, 6 pilot_complete, 283 blocked, 220 open**. Eight Microchip SOIC completions were withdrawn because the selected end silkscreen does not establish clearance for the manufacturer's permitted mould protrusion. Prior assets are archived, exact selections guarded and evidence recorded. Seven other prior completions using this footprint require individual manufacturer-envelope audit. Focused suite: 28 tests and 277 subtests passed, with one AnyIO deprecation warning. Preserve pending approvals and shared packaging.

---

# Current checkpoint: Infineon SOIC driver audit

Live queue: **177 complete, 6 pilot_complete, 275 blocked, 220 open**. Two Infineon driver completions were withdrawn because their manufacturer maximum body and mould protrusion clearance to the selected SOIC-8 end silkscreen is not established. Their assets are archived, and the exact selections are guarded. Fifteen other prior completions using this footprint still require individual manufacturer-envelope audit. Focused regression suite: 29 passed and 269 subtests passed; one AnyIO deprecation warning. Preserve pending approvals and shared packaging.

---

# Current checkpoint: SOIC-8 multi-manufacturer audit

Live queue: **179 complete, 6 pilot_complete, 273 blocked, 220 open**. Twenty-two Infineon, Microchip, onsemi and ST SOIC-8 completions were withdrawn after manufacturer drawings showed the maximum body reaches or crosses the selected footprint end silkscreen. Generator guards protect those exact selections; prior assets are archived in tmp/terra_cad/soic8_multi_audit_originals. Seventeen other prior completions using the footprint still need individual manufacturer-envelope audit. See the blocker guide and queue for exact evidence. The focused suite passed 29 tests and 267 subtests, with one AnyIO deprecation warning. Preserve pending approvals and shared packaging.

---

# Current checkpoint: 22 December 2026, TI SOIC-8 audit

Live queue: **201 complete, 6 pilot_complete, 251 blocked, 220 open**. Fourteen TI D0008A prior completions (including two pilots) were withdrawn because the 5.00 mm maximum body reaches the installed SOIC-8 silkscreen before mould flash. The generator now guards these exact parts against this footprint; prior assets and pinout evidence are archived under tmp/terra_cad/ti_soic8_audit_originals. The blocker guide lists each ID. Audit the other 39 previous completions using this footprint against their own manufacturer drawings; do not assume they have the same envelope. The remaining open TI SOIC-8 interface rows 67 and 70 also cite D0008A. The focused suite passed **28 tests and 245 subtests**, with one AnyIO deprecation warning. Preserve pending approvals, fallback restrictions and shared packaging.

---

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

## Full batch prompt after the five-part trial

```text
/goal Resume and finish the KiCad CAD review in C:\gh\oomp_electronic_version_5.

Read kicad_agents/TERRA_CAD_REVIEW.md and the newest entry in kicad_agents/TERRA_CAD_CHECKPOINT.md. Run python -X utf8 -m kicad_agents.cad_review and use queue/terra_cad_review.csv by exact ID. Historical counts and pilot approvals may have changed.

Finish the pending IDs, then revisit blocked groups where new evidence or approval changes the decision. Preserve completed work, unrelated edits and all fallback restrictions. Check the retained assets on blocked rows and run python -X utf8 -m kicad_agents.cad_review --verify before reporting.

Verify identity, pinout and dimensions against manufacturer drawings and official KiCad masters. Update the source generators, regenerate each resolved ID, compare emitted pins and pads, run library_current and record evidence in the CSV. Never guess geometry, invent hand-solder variants or broaden non-PCB exceptions. Document specific unresolved decisions and move on.

Save progress regularly. Add regression tests and run the focused suite. Continue autonomously until every row is verified complete, legitimately not applicable or has an actionable blocker. Leave shared packaging untouched. Report counts by category, changed IDs, non-PCB items, remaining decisions and test results.
```

## 2026-12-25 post-B1 specialist pass: 5 saved

Starting live scope 143 pending. Live counts after five individually dry-run, saved and verified outcomes: 138 pending, 5 held, 0 newly completed. C1: KBL608 needs the second lead cross-section and finished-hole allowance; EPM1270T144C5N needs the exact 144-contact bank/pin list and package dimensions, with 1270 logic elements distinguished from the catalogue macrocell label. C2: TSOP4836 needs a corrected pin map and tolerance-qualified hole and lens courtyard; LTR-507ALS-01 needs identity and a valid datasheet (the recorded Lite-On URL returned HTML via approved browser); TLP701 needs proof of TP lead form and lands. Each exact ID and fresh evidence is in the live queue. Toshiba TLP350 official PDF was captured and isolated drafts for TLP350, TPS62067 and ADS7128 await coordinator review; no production candidate has yet been promoted. C3 and D1 investigations continue. Baseline focused research and recorder tests: 66 passed. Coordinator is sole queue writer. Next live item is TPS5430DDAR in B2; continue all assignments without pause.

## Post-B1 coordinated review — 10 results

Live `cad_batches --next 1`: 143 total, 133 pending, 8 held, 2 complete. B1 is outside this pass. The last saved result is E2 `electronic_fuse_5_mm_square_plugin_disposable_xucheng_elec_5te_10002r1bt`; the next live ID is B2 `electronic_ic_power_management_buck_converter_soic_8_ep_texas_instruments_tps5430ddar`. Every result was individually dry-run, saved, and part-verified with zero consistency errors.

Completed TLP350 TP1 and TPS62067DSGR using exact-order custom symbols and manufacturer-reference footprints. Both were regenerated twice with matching KiCad outputs, inspected as native contact sheets and had local file tables refreshed; exact-order guards and negative tests passed. TLP350 retains isolation/assembly warning; TPS62067 records 87.2019% exposed-pad paste and thermal-via conditions. Held five C1/C2 devices and three E2 fuses with fresh cited identity, pin, land-pattern or lead-fit evidence in their live reviews. Detailed worker findings and assignment progress are in `tmp/cad_swarm/`.

Continue the pending assignments immediately, preserving approved assets. Next reporting checkpoint at 15 saved results.
