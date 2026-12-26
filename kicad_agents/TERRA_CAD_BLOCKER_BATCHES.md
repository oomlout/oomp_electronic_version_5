# CAD blockers after the Terra retry

**Current handoff** · [Terra research swarm](TERRA_CAD_SWARM.md) · [40 more complete sets, 97 schematic approvals and zero holds](component_records/CAD_RELEASES.md). The tables below preserve the original 148-part snapshot.

23 December 2026 · [Batch CSV](../queue/terra_cad_blocker_batches.csv) · [Review evidence](../queue/terra_cad_review.csv) · [Checkpoint](TERRA_CAD_CHECKPOINT.md) · [Retry rules](TERRA_CAD_RETRY.md)

Terra investigated the last **131** open IDs. It completed **5** and recorded **126** blockers. The earlier reviews left another **22** blocked IDs. All **148** are assigned once below, including the earlier ones so related families stay together. Filter the CSV on `run=latest` to isolate the last run.

| Scope | Completed | Blocked | Open |
|---|---:|---:|---:|
| Latest 131 investigations | 5 | 126 | 0 |
| All 178 retries | 30 | 148 | 0 |

The five new completions were **SN75189ADR**, **SN74CBTD3384DBR**, **74LVX3245MTCX**, **LSM9DS1TR** and **BQ24070RHLR**. The first four used exact symbols with stock footprints. The last used an exact symbol and the TI RHL footprint. The checkpoint reports 191 tests and 743 subtests passing. A fresh consistency check passed across 678 rows. Physical fit still needs its own evidence.

## Where to start

1. **Review A1 before using these entries for purchasing or wiring.** One linked capacitor has ten times the nominal capacitance and a different case. The INA228 source reverses the pin order. The Xinglight LED has conflicting supply and output pins. The display manual disagrees on backlight polarity. A second display has no valid module order.
2. **Start CAD work with B1.** TPS62000 has a TI land example. Use ADXL345 and BMP388 to test a pin-one mark, L86-M33 to test oblong lands, then BM16B to test two soldered mounting lands. The [draft tools](CAD_RESEARCH.md) now support all three features. Verify each application separately and recheck the L86-M33 centre spacing against Fig 27.
3. **Recover drawings in C and request numbered views for D.** Check local copies before new downloads. Ask for a series drawing that names the exact variants it covers. A family name alone cannot establish pin one or finished-hole fit. D3 covers eight BOOMELE connectors and D4 covers six Jing sockets.
4. **Collect purchasing evidence for F and G together.** Ask for order history, BOM lines, or reel and bag labels tied to these IDs. Keep unidentified generic records restricted. Treat work on changed identities in A as a separate migration with aliases and reference checks.

## Batch index

Each row has one primary batch. Secondary requirements still apply. For example, confirming the order for a regulator does not establish an acceptable stencil.

| Work | Latest | Earlier | Total | Batches |
|---|---:|---:|---:|---|
| A · Catalogue contradictions | 19 | 0 | 19 | [A1](#a1) · [A2](#a2) · [A3](#a3) |
| B · Custom CAD and exposed pads | 11 | 1 | 12 | [B1](#b1) · [B2](#b2) · [B3](#b3) |
| C · Package drawings and land qualification | 20 | 0 | 20 | [C1](#c1) · [C2](#c2) · [C3](#c3) |
| D · Connector numbering and mounting | 22 | 12 | 34 | [D1](#d1) · [D2](#d2) · [D3](#d3) · [D4](#d4) · [D5](#d5) |
| E · Relays, buzzers, fuses and lead fit | 19 | 0 | 19 | [E1](#e1) · [E2](#e2) · [E3](#e3) · [E4](#e4) |
| F · Named parts needing order or application evidence | 11 | 9 | 20 | [F1](#f1) · [F2](#f2) · [F3](#f3) |
| G · Generic parts needing specific products | 24 | 0 | 24 | [G1](#g1) · [G2](#g2) · [G3](#g3) |
| **Total** | **126** | **22** | **148** | **24 batches** |

## Using the list

**Research update.** Run the [local search](CAD_RESEARCH.md) before requesting PDFs. It found readable candidates for 101 IDs, including 29 without a listed PDF. The C7243 socket PDF passed the earlier header check but failed the complete-document check. Recapture it before relying on the drawing. The listing counts below describe the original review.

This is a read-only snapshot. The review queue owns status. The [recorder](cad_retry.py) accepts a blocked ID through the explicit post-B1 batch option once per pass. Preserve the previous evidence, restrictions and existing approved assets. Keep the approved MMDT3906DW machine footprint in C3.

Use the CSV's exact `id` to look up the live `result_evidence` and current source. The first evidence entry describes the latest check. Older entries follow “Previous review”. The actions below identify what to do next. Use the [review guide](TERRA_CAD_REVIEW.md) for verification and [intake guide](../ADDING_COMPONENTS.md) for provenance. Respect the approved stock DIP and default silkscreen policies. Check independent electrical and assembly issues.

- **36** records mention browser availability, access denial, HTTP 403 or a timed-out PDF capture in their newest evidence, including 30 from the latest run. The CSV flags these across batches. Some have a cached copy or a second unresolved issue.
- **73** rows list a local PDF. All 73 paths existed and began with a PDF header when checked. Of these, 18 are under `tmp/`. Check identity and relevant pages before importing an applicable temporary copy with its provenance. The other 75 rows have no listed path and may still cite local material in the evidence.
- Each part link below opens its current `parts_source` record. Names are abbreviated for navigation. A legacy name can itself be the issue.

## A · Catalogue contradictions

### A1

**Correct dangerous catalogue mismatches · 5 parts**

Check these before relying on purchasing or pin data. Document the intended order, reconcile the source and check affected links. Treat ID changes as separate migrations.

| Source | Next action |
|---|---|
| [CA45 / C6387914](../parts_source/electronic_capacitor_3216_avx_a_tantalum_4_7_micro_farad_16_volt/working.yaml) | Choose the intended 4.7 µF 3216 A part or the linked 47 µF 3528 B part before changing procurement. |
| [INA228](../parts_source/electronic_ic_power_monitor_current_monitor_vssop_10_texas_instruments_ina228/working.yaml) | Confirm the INA228 order and reconcile the reversed ten-pin map and DGS drawing against TI's top view. |
| [XL-1010RGBC](../parts_source/electronic_led_1010_rgb_ws2812b_xinglight_1010rgbc/working.yaml) | Establish 2812B versus WS2812B equivalence. Resolve the DOUT and VDD swap on pins 1 and 2 and obtain the missing land width. |
| [QT200H1201](../parts_source/electronic_display_tft_2_inch_240_x_320_pixel_ips_spi_12_pin_szhtc_qt200h1201/working.yaml) | Resolve the QT200H1201 manual's contradictory A/K polarity by vendor confirmation or measurement. Establish flex termination. |
| [16×2 LCD](../parts_source/electronic_display_lcd_character_16_by_2_backlight_yellow/working.yaml) | Identify the yellow-backlit LCD module. The removed XL-1608UYC-06 LED listing cannot identify it. Verify interface and mounting. |

### A2

**Correct function and manufacturer in canonical IDs · 5 parts**

Prepare alias and reference changes for the exact IDs whose documented functions disagree with their names. Verify functions independently of geometry.

| Source | Next action |
|---|---|
| [SN65LVDS32DR](../parts_source/electronic_ic_interface_quad_lvds_line_driver_soic_16_texas_instruments_sn65lvds32dr/working.yaml) | Reclassify SN65LVDS32DR as a quad receiver. Check enable polarity and the proposed receiver symbol. |
| [SN74LVCR162245DGGR](../parts_source/electronic_ic_logic_16_bit_registered_bus_transceiver_tssop_48_texas_instruments_sn74lvcr162245dggr/working.yaml) | Correct registered to asynchronous for SN74LVCR162245DGGR. Check bus hold, output resistors and all 48 terminals. |
| [RFCMF1220100M4T](../parts_source/electronic_transformer_surface_mount_usb_coilcraft_rfcmf1220100m4t/working.yaml) | Reconcile Walsin common-mode filter versus Coilcraft transformer. Obtain winding endpoint numbering and recommended lands. |
| [ESP-12S](../parts_source/electronic_ic_microcontroller_wifi_bluetooth_module_esp_12s_espressif_esp_12s/working.yaml) | Confirm ESP-12S maker and Wi-Fi capabilities. Obtain its own pad drawing and antenna keepout. |
| [ESP8285H16](../parts_source/electronic_ic_microcontroller_wifi_bluetooth_qfn_33_5_mm_x_5_mm_espressif_esp8285h16/working.yaml) | Confirm ESP8285H16 purchase and Wi-Fi classification. Verify 32 perimeter contacts, grounded pad 33 and paste. |

### A3

**Resolve conflicting parts and package names · 9 parts**

Get a decision on which exact physical item the record should represent. Keep any alternative manufacturer or order as a distinct candidate.

| Source | Next action |
|---|---|
| [Si7211](../parts_source/electronic_ic_sensor_hall_effect_sot_23_5_silicon_labs_si7211_b_00_iv/working.yaml) | Resolve Si7211 three versus five leads with Silicon Labs and the purchased package before changing the ID. |
| [ML414H](../parts_source/electronic_battery_coin_cell_6_8_mm_maxell_ml414h/working.yaml) | Reconcile Maxell versus Seiko ML414H and the welded-tab suffix. Verify polarity and lands. |
| [MLT-8530](../parts_source/electronic_buzzer_surface_mount_mu_rata_mlt_8530/working.yaml) | Resolve Murata versus Huaneng MLT-8530 using the badge BOM and C94599. Obtain polarity and dummy-pad layout. |
| [SM04B-GH-TF](../parts_source/electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf/working.yaml) | Confirm SM04B-GH-TF versus GHS-TB and the actual mechanical mounts and pin order. |
| [U.FL](../parts_source/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1/working.yaml) | Resolve I-PEX versus Hirose U.FL from the order and verify RF land and clearance. |
| [NX3225GD](../parts_source/electronic_crystal_2016_surface_mount_4_pin_26_mhz_20_pf_txc_nx3225gd/working.yaml) | Identify the actual crystal maker, series, body size and four-pad case map behind TXC NX3225GD. |
| [IN-S126ATG](../parts_source/electronic_led_1206_bottom_green/working.yaml) | Decide top versus bottom emission for IN-S126ATG. Check polarity, board opening and lands. |
| [SK6812MINI-E](../parts_source/electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_e/working.yaml) | Confirm SK6812MINI-E-012 applicability and 3535 versus 3.2 × 2.8 body. Qualify lands and reverse-mount cutout. |
| [GT-TC026](../parts_source/electronic_switch_tactile_through_hole_gt_tc026x_hxxx_lx/working.yaml) | Resolve the SMD switch in a through-hole ID. Obtain GT-TC026 suffix, height, paired contacts and lands. |

## B · Custom CAD and exposed pads

### B1

**Build five exact CAD examples · 5 parts**

Start with TPS62000 and test each helper change independently. Require manufacturer views, pin maps, negative tests and actual preview inspection.

| Source | Next action |
|---|---|
| [TPS62000DGSR](../parts_source/electronic_ic_power_management_buck_converter_vssop_10_texas_instruments_tps62000dgsr/working.yaml) | Use TI DGS lands and exact TPS62000 symbol. Verify PG type, orientation, row centres, mask and paste. |
| [ADXL345](../parts_source/electronic_sensor_accelerometer_lga_14_analog_devices_adxl345/working.yaml) | Add a tested pin-one mark. Reconstruct ADXL345 Fig 59 lands and check reserved pins and body limits. |
| [BMP388](../parts_source/electronic_sensor_pressure_temperature_lga_10_bosch_bmp388/working.yaml) | Reuse the mark for BMP388, transform the bottom view once and verify SPI and I²C pin roles. |
| [L86-M33](../parts_source/electronic_sensor_gnss_module_quectel_l86_m33/working.yaml) | Add oblong SMD lands for L86-M33. Check pin one, antenna placement and 3 mm service clearance. |
| [BM16B-SRSS-TB](../parts_source/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_16_pin_jst_bm16b_srss_tb/working.yaml) | Support explicitly mechanical unnumbered SMD lands for BM16B. Test 16 electrical contacts and two soldered anchors. |

### B2

**Reproduce TI exposed-pad recommendations · 3 parts**

Compare each TI stencil to actual mask, copper and paste apertures. Use the BQ24070 test approach. Keep assembly exceptions explicit.

| Source | Next action |
|---|---|
| [TPS5430DDAR](../parts_source/electronic_ic_power_management_buck_converter_soic_8_ep_texas_instruments_tps5430ddar/working.yaml) | Check TPS5430 DAP grounding, mask and full paste at the specified stencil thickness. Verify EP9 and thermal path. |
| [TPS62067DSGR](../parts_source/electronic_ic_power_management_buck_converter_wson_8_ep_2x2_texas_instruments_tps62067dsgr/working.yaml) | Match TPS62067 copper, paste and via treatment or get reduced-paste approval. Verify PG and ground pad 9. |
| [ADS7128IRTER](../parts_source/electronic_ic_converter_analog_to_digital_converter_wqfn_16_texas_instruments_ads7128irter/working.yaml) | Match ADS7128 single stencil aperture or obtain assembly approval. Verify multifunction pins and thermal pad 17. |

### B3

**Qualify WCH and Infineon exposed pads · 4 parts**

Get package-specific limits before changing the stencil or exposed-pad numbering. Check normal supply pins separately.

| Source | Next action |
|---|---|
| [CH342F](../parts_source/electronic_ic_converter_usb_to_serial_converter_qfn_24_wch_ch342f/working.yaml) | Obtain CH342F EP dimensions and aperture. Explicitly map pin 0 to 25 and check mandatory GND2. |
| [CH343P](../parts_source/electronic_ic_converter_usb_to_serial_converter_qfn_16_3_mm_x_3_mm_wch_ch343p/working.yaml) | Establish CH343P mask and paste limits. Verify mapping 0 to 17 and mandatory GND2. |
| [SLB9665](../parts_source/electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9665/working.yaml) | Confirm SLB9665 VQ or XQ suffix and correct drawing. Check perimeter, EP size, stencil and via constraints. |
| [SLB9670](../parts_source/electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670/working.yaml) | Confirm SLB9670 suffix, pin 14 supply and grounded EP. Obtain stencil and via limits. |

## C · Package drawings and land qualification

### C1

**Recover semiconductor drawings · 8 parts**

Start with exact manufacturer package addenda. Check cached PDFs for missing pages and order applicability before using the approved browser workflow.

| Source | Next action |
|---|---|
| [DG419DY](../parts_source/electronic_ic_logic_spdt_analog_switch_soic_8_vishay_intertech_dg419dy_t1_e3/working.yaml) | Obtain Vishay DY package and lands. Verify DG419 switch sense for both logic levels. |
| [KBL608](../parts_source/electronic_diode_bridge_rectifier_kbl_mdd_microdiode_semiconductor_kbl608/working.yaml) | Obtain KBL608 rather than KBL4 evidence. Verify terminal sequence, lead section and holes. |
| [SRV05](../parts_source/electronic_diode_tvs_array_sot_23_6_protek_srv054pt7/working.yaml) | Identify C85364 maker and exact SRV05 pin map, rail connections and SOT-23-6 pattern. |
| [EPM1270](../parts_source/electronic_ic_cpld_cpld_1270_macrocells_tqfp_144_intel_altera_epm1270t144c5n/working.yaml) | Obtain exact EPM1270 T144 pin file and drawing. Map all 144 contacts, including bank supplies and JTAG. |
| [IR2136](../parts_source/electronic_ic_driver_three_phase_gate_driver_soic_28_infineon_ir2136strpbf/working.yaml) | Find the IR2136 SOIC-28 package and terminal drawing. Check NC pins and isolation. |
| [AP4953GM](../parts_source/electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_dual_30_volt_5_amp_apec_advanced_power_elec_ap4953gm/working.yaml) | Obtain numbered AP4953GM dual-channel terminals and SO-8 mechanical drawing. |
| [FDS4935BZ](../parts_source/electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_dual_30_volt_6_9_amp_onsemi_fds4935bz/working.yaml) | Obtain FDS4935BZ SO-8 dimensions. Check paired drains, gate protection and thermal fit. |
| [SN74LVCH16245ADLR](../parts_source/electronic_ic_logic_16_bit_bus_transceiver_tri_state_ssop_48_300mil_texas_instruments_sn74lvch16245adlr/working.yaml) | Recover TI DL 48 mechanical drawing. Verify SSOP pitch, lead span and both eight-bit groups. |

### C2

**Recover optical and isolation evidence · 7 parts**

Check lead forms, viewing direction and electrical pin functions. Use stock DIP defaults where the exact DIP package is established.

| Source | Next action |
|---|---|
| [TLP701](../parts_source/electronic_ic_optocoupler_gate_driver_optocoupler_soic_6_toshiba_tlp701_tp_f/working.yaml) | Obtain the Toshiba TLP701 TP formed-lead drawing and lands. Check NC and creepage. |
| [EL817(B)-F](../parts_source/electronic_ic_optocoupler_phototransistor_output_optocoupler_dip_4_everlight_el817_b_f/working.yaml) | Confirm EL817(B)-F package and lead form, then apply DIP-4 defaults with isolation warning if confirmed. |
| [ITR8105](../parts_source/electronic_photointerrupter_dip_4_everlight_itr8105/working.yaml) | Recover ITR8105 optical slot view and terminal numbering, then verify holes. |
| [ITR8402-A](../parts_source/electronic_photointerrupter_dip_4_everlight_itr8402_a/working.yaml) | Recover the separate ITR8402-A slot and terminal view. Verify lead fit and orientation. |
| [LTR-507ALS-01](../parts_source/electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01/working.yaml) | Establish LTR-507ALS-01 identity and pin count. Check bus, NC, power and optical face. |
| [TSOP4836](../parts_source/electronic_ir_receiver_sip_3_36_khz_vishay_intertech_tsop4836/working.yaml) | Recover Vishay TSOP48 sheet 82459. Verify TSOP4836 pin order, lens direction and lead fit. |
| [TLP350](../parts_source/electronic_ic_optocoupler_gate_driver_optocoupler_sop_8_toshiba_tlp350_tp1_f/working.yaml) | Inspect Toshiba TLP350 TP1 formed-lead drawing and isolation. Pin 7 must stay NC. |

### C3

**Qualify specific land patterns · 5 parts**

Obtain the recommended PCB drawing or a documented manufacturing tolerance analysis. Preserve the existing approved subset on MMDT3906DW.

| Source | Next action |
|---|---|
| [W25Q16JVUXIQ](../parts_source/electronic_ic_memory_spi_nor_flash_uson_8_winbond_w25q16jvuxiq/working.yaml) | Obtain Winbond UX USON eight-pad land and stencil guidance without an exposed pad. |
| [MMDT3906DW](../parts_source/electronic_transistor_sot_363_6_bipolar_pnp_dual_general_purpose_40_volt_200_milliamp_cbi_mmdt3906dw/working.yaml) | Preserve the approved SOT-363 machine footprint. Qualify extreme spacing and lead width, then check dual-PNP mapping. |
| [ULN2003AFWG](../parts_source/electronic_ic_driver_darlington_array_soic_16_toshiba_uln2003afwg/working.yaml) | Obtain Toshiba SOL16 lands or document worst-case pad overlap for ULN2003AFWG. |
| [MT29F1G01ABAFDWB](../parts_source/electronic_ic_memory_spi_nand_flash_1_gbit_updfn_8_micron_mt29f1g01abafdwb/working.yaml) | Correct Micron WB dimensions and obtain no-EP land and stencil evidence for eight square terminals. |
| [PRTR5V0U2F](../parts_source/electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115/working.yaml) | Find the SOT886 annex. Compare actual copper to mask openings, minimum web and pin-one marking. |

## D · Connector numbering and mounting

### D1

**Straight and bent headers · 11 parts**

Collect guaranteed post and position limits for each pitch, compare worst-case diagonals with finished holes and establish a physical pin-one reference. Keep sockets and bent legs distinct.

| Source | Next action |
|---|---|
| [C3408](../parts_source/electronic_connector_header_1_27_mm_pitch_through_hole_50_pin/working.yaml) | C3408 needs a custom 1×50 vertical pattern, pin-one end and 1.27 mm post fit. |
| [C3409](../parts_source/electronic_connector_header_1_27_mm_pitch_through_hole_dual_row_100_pin/working.yaml) | C3409 needs an exact 2×50 mechanical drawing and tolerances for its 1.27 mm grid. |
| [C3411](../parts_source/electronic_connector_header_2_mm_pitch_through_hole_40_pin/working.yaml) | C3411 requires guaranteed 2 mm header pin section and hole clearance before choosing stock. |
| [C3412](../parts_source/electronic_connector_header_2_mm_pitch_through_hole_dual_row_80_pin/working.yaml) | C3412 requires both 2 mm rows, odd/even convention and actual post limits. |
| [C7243](../parts_source/electronic_connector_header_2_mm_pitch_through_hole_40_pin_boomele_boom_precision_elec_2_0_1_40pfemale/working.yaml) | C7243 needs the female tail offset, engagement depth and terminal tolerance. |
| [C7242](../parts_source/electronic_connector_header_2_mm_pitch_through_hole_dual_row_80_pin_boomele_boom_precision_elec_2_0_2_40pfemale/working.yaml) | C7242 needs the exact 2×40 female drawing, tail and overall length. |
| [C3407](../parts_source/electronic_connector_header_2_mm_pitch_through_hole_right_angle_dual_row_80_pin/working.yaml) | C3407 requires the near and far row mapping and bend height against the PCB edge. |
| [C3413](../parts_source/electronic_connector_header_2_mm_pitch_through_hole_right_angle_40_pin/working.yaml) | C3413 needs the reverse-bend view, tail and carrier dimensions. |
| [C2333](../parts_source/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_80_pin/working.yaml) | C2333 requires numbered mating end and 2.54 mm array hole fit. |
| [C3410](../parts_source/electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_dual_row_80_pin/working.yaml) | C3410 requires leg-to-pad mapping, bend position and edge clearance. |
| [61030621121](../parts_source/electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_6_pin_wurth_electronics_61030621121/working.yaml) | Obtain Würth 61030621121 drawing and resolve the conflicting pin grid and dimensions. |

### D2

**Keyed IDC headers · 4 parts**

Match the triangle and key to the numbered mating view, then verify row numbering, shroud and finished-hole tolerances. Use corrected position counts.

| Source | Next action |
|---|---|
| [IDC C5665](../parts_source/electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_10_pin/working.yaml) | C5665 check 2×5 at 2.54 mm and exact family order. |
| [IDC C3406](../parts_source/electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_16_pin/working.yaml) | C3406 check 2×8 at 2.54 mm despite misleading 2×5 supplier text. |
| [IDC C3405](../parts_source/electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_20_pin/working.yaml) | C3405 check 2×10 at 2.54 mm despite misleading 2×5 supplier text. |
| [IDC C5661](../parts_source/electronic_connector_idc_box_header_2_mm_pitch_through_hole_dual_row_10_pin/working.yaml) | C5661 confirm B-2-57 suffix and design the 2 mm 2×5 pattern separately. |

### D3

**BOOMELE PH and XH · 8 parts**

Seek one applicable keyed mating view per series and separate evidence for the right-angle part. Confirm numbered positions and finished-hole limits before adopting any JST pattern.

| Source | Next action |
|---|---|
| [PH-2A](../parts_source/electronic_connector_jst_ph_2_mm_pitch_through_hole_2_pin_boomele_boom_precision_elec_ph_2a/working.yaml) | PH-2A verify tail extremes and adequate finished bore. |
| [PH-3A](../parts_source/electronic_connector_jst_ph_2_mm_pitch_through_hole_3_pin_boomele_boom_precision_elec_ph_3a/working.yaml) | PH-3A determine whether the alternate hole drawing applies to C2320. |
| [PH-4A](../parts_source/electronic_connector_jst_ph_2_mm_pitch_through_hole_4_pin_boomele_boom_precision_elec_ph_4a/working.yaml) | PH-4A check maximum square tail diagonal against minimum finished bore. |
| [PH-5A](../parts_source/electronic_connector_jst_ph_2_mm_pitch_through_hole_5_pin_boomele_boom_precision_elec_ph_5a/working.yaml) | PH-5A recover C2322 drawing or prove series applicability. |
| [PH-6AW](../parts_source/electronic_connector_jst_ph_2_mm_pitch_through_hole_right_angle_6_pin_boomele_boom_precision_elec_ph_6aw/working.yaml) | PH-6AW obtain the right-angle mating view, tolerances and clearance. |
| [XH-3A](../parts_source/electronic_connector_xh_2_5_mm_pitch_through_hole_3_pin/working.yaml) | XH-3A compare the keyed orientation and 2.50 mm pitch to the proposed housing. |
| [XH-5A](../parts_source/electronic_connector_xh_2_5_mm_pitch_through_hole_5_pin/working.yaml) | XH-5A check the five-position tolerance stack and keyed view. |
| [XH-6A](../parts_source/electronic_connector_xh_2_5_mm_pitch_through_hole_6_pin/working.yaml) | XH-6A check the six-position tolerance stack and keyed view. |

### D4

**Jing USB-A sockets · 6 parts**

Gather numbered component-side views or exact-sample continuity results. Record connector face, signal order, shell grounding, slots and board edge per order.

| Source | Next action |
|---|---|
| [Jing 903](../parts_source/electronic_connector_usb_a_through_hole_4_pin_right_angle_jing_extension_of_the_electronic_co_903_232a1011d10100/working.yaml) | Recover the missing 903 PCB layout and shield anchoring. |
| [Jing 901](../parts_source/electronic_connector_usb_a_through_hole_4_pin_right_angle_jing_extension_of_the_electronic_co_901_211a1021d10100/working.yaml) | Establish 901 view direction and shell mapping without mirroring the signal order. |
| [Jing 907](../parts_source/electronic_connector_usb_a_through_hole_8_pin_right_angle_jing_extension_of_the_electronic_co_907_111a1012d10200/working.yaml) | Map each 907 stacked port to its row. Verify all four shell holes. |
| [Jing 912](../parts_source/electronic_connector_usb_a_surface_mount_4_pin_shenzhen_jing_tuo_jin_electronics_912121a2023s10100/working.yaml) | Check 912 SMT signal orientation and slotted retention. |
| [Jing 902 A1011](../parts_source/electronic_connector_usb_a_through_hole_4_pin_jing_extension_of_the_electronic_co_902_131a1011d10100/working.yaml) | Verify 902 A1011 blade dimensions and 14 mm shell centres. Reject the 13.14 mm substitute. |
| [Jing 902 A1021](../parts_source/electronic_connector_usb_a_through_hole_4_pin_right_angle_jing_extension_of_the_electronic_co_902_131a1021d10100/working.yaml) | Verify 902 A1021 independently, including pin-one view and shell holes. |

### D5

**Other connector views and termination · 5 parts**

Resolve each contact-to-board transformation before drawing pads. Verify access and retention on a mating assembly.

| Source | Next action |
|---|---|
| [Kangnex 4-pole](../parts_source/electronic_connector_terminal_block_3_81_mm_pitch_right_angle_4_pin/working.yaml) | Kangnex four-pole 3.81 mm plug face to PCB view, tail fit and plug clearance. |
| [Kangnex 2-pole](../parts_source/electronic_connector_terminal_block_5_08_mm_pitch_right_angle_2_pin/working.yaml) | Kangnex two-pole 5.08 mm plug face to PCB view, tail fit and plug clearance. |
| [DC003 C3791](../parts_source/electronic_connector_dc_power_jack_through_hole_right_angle_boomele_boom_precision_elec_dc003_with_head_1_0/working.yaml) | Confirm C3791 centre diameter and identity. Measure switched states with plug in and out and check slots. |
| [BMV080](../parts_source/electronic_sensor_particulate_matter_module_bosch_bmv080/working.yaml) | Choose the actual BMV080 mating connector and translate its numbered view to 13 flex functions. Keep pin 13 floating. |
| [SHOU HAN USB-C](../parts_source/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073/working.yaml) | Map 16 SHOU HAN USB-C contacts to 12 lands and shield. Check four slots, locating holes and board edge. |

## E · Relays, buzzers, fuses and lead fit

### E1

**Hongfa relays · 6 parts**

Use de-energised continuity or an authoritative terminal diagram. Convert bottom to board view once. Verify contact blades, coil holes, maximum body and isolation.

| Source | Next action |
|---|---|
| [JZC-33F](../parts_source/electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jzc_33f_012_hs3_555/working.yaml) | Confirm JZC-33F 3(555) suffix and view before comparing to G5Q. |
| [JQX-105F](../parts_source/electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jqx_105f_1_012d_1hs/working.yaml) | Recover the JQX-105F exact coil, contact and anchor drawing. |
| [HF32F](../parts_source/electronic_relay_through_hole_12_volt_coil_spdt_hongfa_hf32f_012_zs3/working.yaml) | Map the offset HF32F changeover terminal to NO or NC and check five holes. |
| [HFD23](../parts_source/electronic_relay_through_hole_12_volt_coil_spdt_hongfa_hfd23_012_1zs/working.yaml) | Verify HFD23 dual commons and contact state. Check six holes and maximum courtyard. |
| [HF49FD](../parts_source/electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_hf49fd_012_1h11/working.yaml) | Qualify HF49FD contact-blade diagonal against the finished hole before accepting the layout. |
| [JZC-32F](../parts_source/electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jzc_32f_012_hs3_555/working.yaml) | Validate JZC-32F coil and contact spacing using the 1H view. Do not substitute JQC-3FF. |

### E2

**Fuses and holders · 5 parts**

Establish which device is sold, how many terminals it has and how it mounts. Reconcile conflicting ID descriptions before making the hole pattern.

| Source | Next action |
|---|---|
| [0251.500NRT1L](../parts_source/electronic_fuse_2_8_x_7_1_mm_glass_plugin_disposable_littelfuse_0251_500nrt1l/working.yaml) | Confirm 0.5 A PICO II axial wire diameter and bend clearance versus cartridge identity. |
| [XC 3F](../parts_source/electronic_fuse_3_6_x_10_mm_glass_plugin_disposable_xucheng_elec_3f_1000212000r1n/working.yaml) | Resolve XC 3F leaded versus cartridge and get exact order drawing. |
| [XC 5TE](../parts_source/electronic_fuse_5_mm_square_plugin_disposable_xucheng_elec_5te_10002r1bt/working.yaml) | Resolve XC 5TE radial versus square cartridge and establish lead forming or bore allowance. |
| [C3130 clip](../parts_source/electronic_fuse_5_x_20_mm_clip_fuseholder_xucheng_elec_5x20_environmentally_friendly_fuse_clip_socket/working.yaml) | Confirm one clip versus a pair and document spacing and slot fit. |
| [BLX-A XC-7](../parts_source/electronic_fuse_5_x_20_mm_bracket_fuseholder_xucheng_elec_5x20_blx_atype_fuse_holder_xc_7/working.yaml) | Obtain BLX-A XC-7 terminal centres and cap clearance. The 22 mm body dimension cannot establish pitch. |

### E3

**Buzzers · 4 parts**

Collect polarity and terminal orientation evidence. Distinguish wire leads from PCB leads and keep the sound port clear.

| Source | Next action |
|---|---|
| [HND-3015B](../parts_source/electronic_buzzer_through_hole_jiangsu_huaneng_elec_hnd_3015b/working.yaml) | Obtain the HND-3015B drawing. The A illustration cannot prove B mounting. |
| [HYG-9605B](../parts_source/electronic_buzzer_surface_mount_hydz_hyg9605b/working.yaml) | Establish HYG-9605B polarity mapping and reviewed land dimensions. |
| [HND-2310B](../parts_source/electronic_buzzer_through_hole_jiangsu_huaneng_elec_hnd_2310b/working.yaml) | Verify HND-2310B lead polarity and tolerances for the 15 mm pitch. |
| [HND-2319](../parts_source/electronic_buzzer_through_hole_jiangsu_huaneng_elec_hnd_2319/working.yaml) | Resolve HND-2319 diameter discrepancy and polarity, then check lead fit. |

### E4

**Lead forming and finished holes · 4 parts**

Compare the maximum lead section and position with minimum finished bores. Record any applicable forming process and thermal conditions.

| Source | Next action |
|---|---|
| [NTC 10D-9](../parts_source/electronic_ntc_thermistor_through_hole_10_ohm_1_a_ruilon_ntc_10d_9/working.yaml) | Resolve the NTC10D-9 1 A versus 2 A discrepancy and qualify disc clearance and lead spacing. |
| [NTC 5D-7](../parts_source/electronic_ntc_thermistor_through_hole_5_ohm_2_a_ruilon_ntc_5d_7/working.yaml) | Confirm NTC5D-7 maker, allowable forming and thermal clearance. Avoid misleading capacitor identification. |
| [GBU808](../parts_source/electronic_diode_bridge_rectifier_gbu_mdd_microdiode_semiconductor_gbu808/working.yaml) | Establish GBU808 insertion depth and lead feature before checking cumulative pitch and thermal conditions. |
| [CJ431-TA](../parts_source/electronic_ic_power_management_voltage_reference_to_92_3_jiangsu_changjing_electronics_technology_co_ltd_cj431_ta/working.yaml) | Qualify a CJ431 inline bore with positive clearance or obtain lead-forming evidence. |

## F · Named parts needing order or application evidence

### F1

**Confirm IC and transistor orders · 12 parts**

Search BOMs, invoices or labels for exact orders. Manufacturer suffix equivalence must cover package and pin behaviour. These records have additional electrical checks.

| Source | Next action |
|---|---|
| [MY1690X-16S](../parts_source/electronic_ic_audio_audio_player_so_16_my_semi_my1690x_16s/working.yaml) | Link MY Semi to Shenzhen Maiyou and resolve the MY1690X pitch range and LDO bypass connections. |
| [CY8CMBR3102](../parts_source/electronic_ic_capacitive_touch_controller_controller_soic_8_infineon_cy8cmbr3102/working.yaml) | Confirm CY8CMBR3102-SX1I. Check bidirectional roles, reset at boot and regulator bypass. |
| [CH340E](../parts_source/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e/working.yaml) | Confirm CH340E pitch and order. Represent V3 correctly in both supply modes. |
| [PCA9554PW](../parts_source/electronic_ic_logic_io_expander_tssop_16_texas_instruments_pca9554pw/working.yaml) | Establish PCA9554PWR revision. Check INT polarity, supply names and PW lands. |
| [AP7361C 3.3 V](../parts_source/electronic_ic_power_management_linear_voltage_regulator_dfn_8_diodes_ap7361c_3_3v/working.yaml) | Confirm AP7361C-33FGE-7. Reject the 2 mm master, verify centre ground pad 9, lands and paste. |
| [ACS712](../parts_source/electronic_ic_sensor_hall_effect_current_sensor_soic_8_allegro_acs712/working.yaml) | Choose the purchased ACS712 current range and suffix. Check current path, isolation, lands and toe clearance. |
| [Si7201-B-06-IV](../parts_source/electronic_ic_sensor_hall_effect_sot_23_silicon_labs_si7201_b_06_iv/working.yaml) | Establish Si7201-B-06-IV order, output polarity and toleranced SOT-23 geometry. |
| [C7127](../parts_source/electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_texas_instruments_sn74alvc16244adggrg4/working.yaml) | Resolve the combined SN74ALVC16244ADGGRG4 listing against TI's separate orders. |
| [HEF4014BT](../parts_source/electronic_ic_logic_parallel_in_serial_out_shift_register_soic_16_nexperia_hef4014bt/working.yaml) | Verify HEF4014BT suffix equivalence and build a synchronous-load symbol. |
| [TLP185 C7240](../parts_source/electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_toshiba_tlp185_gb_tplse/working.yaml) | Complete the truncated TLP185 SE order and verify SO6 pad fit and creepage. |
| [MMBT4403](../parts_source/electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403/working.yaml) | Obtain the onsemi MMBT4403 order or establish suffix equivalence. Verify lead order. |
| [SN74CBT3384APWRG4](../parts_source/electronic_ic_logic_10_bit_fet_bus_switch_tssop_24_texas_instruments_sn74cbt3384apwrg4/working.yaml) | Verify SN74CBT3384APWRG4 against the archived TI order table and check passive switch terminals. |

### F2

**Confirm RF, GNSS and passive identities · 5 parts**

Identify the purchased version, then obtain the exact application drawing and any antenna, load or mounting requirements.

| Source | Next action |
|---|---|
| [NDR C2275](../parts_source/electronic_crystal_smd_5050_8p_surface_mount_saw_resonator_made_in_china_ndr_420_315_8p/working.yaml) | Resolve the NDR 420 maker and frequency. Verify case ground and unpopulated contacts. |
| [LBMF1608T100K](../parts_source/electronic_inductor_0603_10_micro_henry_taiyo_yuden_lbmf1608t100k/working.yaml) | Confirm LBMF1608T100K and obtain full spec or analyse 0603 land tolerances. |
| [DAN-F10N](../parts_source/electronic_sensor_gnss_module_u_blox_dan_f10n/working.yaml) | Confirm DAN-F10N order and resolve pin 21 GND versus RXD before mapping 56 contacts. |
| [NEO-F10N](../parts_source/electronic_sensor_gnss_module_u_blox_neo_f10n/working.yaml) | Confirm NEO-F10N suffix. Check 24 contacts, SAFEBOOT link and antenna keepout. |
| [ANT3216LL00R2400A](../parts_source/electronic_antenna_3216_surface_mount_ceramic_yageo_ant3216ll00r2400a/working.yaml) | Establish the ANT3216 S2 electrical function and matching layout. Do not assume ground. |

### F3

**Identify switch options · 3 parts**

Match exact switch orders to actuator, contact pairs, ground tabs and land drawings.

| Source | Next action |
|---|---|
| [DSHP03TS](../parts_source/electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s/working.yaml) | Identify the complete C&K DSHP03TS order and verify its contact states. |
| [PTS636](../parts_source/electronic_switch_tactile_surface_mount_ck_pts636/working.yaml) | Determine PTS636 lead form, height and ground option. |
| [Alps SKRK](../parts_source/electronic_switch_tactile_surface_mount_alps_alpine_skr_k/working.yaml) | Establish the purchased Alps SKRK variant or other switch before choosing a footprint. |

## G · Generic parts needing specific products

### G1

**Identify generic sockets and connectors · 10 parts**

Obtain a specific manufacturer order and drawing for each. Keep generic descriptions restricted if there is no evidence of an exact product.

| Source | Next action |
|---|---|
| [microSD friction](../parts_source/electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit/working.yaml) | Friction microSD needs detect state, shield anchors and card travel. |
| [microSD push-push](../parts_source/electronic_connector_micro_sd_push_push_micro_sd_external_pin/working.yaml) | Push-push microSD needs its own detect state, anchors and ejection travel. |
| [Micro-USB](../parts_source/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb/working.yaml) | Identify the original micro-USB socket behind the RocketScream library name and verify shell mounting. |
| [TRRS jack](../parts_source/electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs/working.yaml) | Identify the TRRS jack and document contacts with plug in and out. |
| [CR1220 holder](../parts_source/electronic_connector_coin_cell_holder_through_hole_cr1220/working.yaml) | Identify the CR1220 holder, polarity, hole pattern and extraction clearance. |
| [GNSS header](../parts_source/electronic_connector_gnss_header_2_mm_pitch_surface_mount_20_pin_plug_in_conn_02x10_gnss_plug_in_header/working.yaml) | Identify the GNSS 2×10 SMT header and check row spacing and anchors. |
| [SMT socket](../parts_source/electronic_connector_header_1_27_mm_pitch_surface_mount_10_pin_socket_header_female_5x2_1_27_mm_smd/working.yaml) | Identify the 1.27 mm 2×5 SMT socket and verify pin one and lands. |
| [Locking 6-way](../parts_source/electronic_connector_jst_1_25_mm_pitch_surface_mount_6_pin_locking_jst_smd_1_25_mm_6_locking/working.yaml) | Identify the locking six-way 1.25 mm connector and verify latch and retention. |
| [Edge SMA](../parts_source/electronic_connector_sma_edge_mount/working.yaml) | Identify edge SMA and match PCB thickness, launch and grounding. |
| [USB-C 12-pin](../parts_source/electronic_connector_usb_c_surface_mount_12_pin_usb_c_12_pin_generic/working.yaml) | Identify the 12-contact USB-C socket. Establish common pins, shell and edge position. |

### G2

**Identify generic passives, LED and transistors · 9 parts**

Recover a manufacturer and order for each part before inferring terminal roles or geometry. Keep the three capacitor envelopes distinct.

| Source | Next action |
|---|---|
| [220 µF 6.3 mm](../parts_source/electronic_capacitor_6_3_mm_diameter_7_7_mm_tall_electrolytic_220_micro_farad_10_volt/working.yaml) | Identify the 6.3 × 7.7 mm 220 µF 10 V capacitor, polarity and mounting style. |
| [680 µF](../parts_source/electronic_capacitor_8_mm_diameter_14_5_mm_tall_electrolytic_680_micro_farad_16_volt/working.yaml) | Resolve 680 µF 16 V 8 × 14.5 mm versus placeholder dimensions and terminal style. |
| [220 µF 8 mm](../parts_source/electronic_capacitor_8_mm_diameter_6_5_mm_tall_electrolytic_220_micro_farad_10_volt/working.yaml) | Identify the 8 × 6.5 mm 220 µF 10 V capacitor and terminal style. |
| [3225 crystal](../parts_source/electronic_crystal_3225_surface_mount_4_pin_3_579545_mhz_20_pf/working.yaml) | Identify the 3.579545 MHz 3225 crystal. Check resonator and case contacts. |
| [0806 inductor](../parts_source/electronic_inductor_0806_2_2_micro_henry/working.yaml) | Identify the 0806 2.2 µH inductor and replace placeholder dimensions. |
| [1205 RGB](../parts_source/electronic_led_1205_rgb/working.yaml) | Identify the 1205 RGB LED and determine common polarity and viewing orientation. |
| [SOT-23 PNP](../parts_source/electronic_transistor_sot_23_bipolar_pnp/working.yaml) | Identify the SOT-23 PNP order and verify base, collector and emitter. |
| [SOT-23 MOSFET](../parts_source/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode/working.yaml) | Identify the SOT-23 N-channel MOSFET and verify gate, drain and source. |
| [Dual MOSFET](../parts_source/electronic_transistor_sot_363_6_mosfet_n_channel_dual/working.yaml) | Identify both channels of the SOT-363 MOSFET from a device sheet rather than a package outline. |

### G3

**Identify generic sensors and controls · 5 parts**

Recover the specific module or mechanism and a numbered terminal view. Verify physical clearance in use.

| Source | Next action |
|---|---|
| [MQ sensor](../parts_source/electronic_sensor_mq_6_pin/working.yaml) | Identify the MQ sensor model and map heater and sensing leads. |
| [AM312](../parts_source/electronic_sensor_pir_3_pin_am312/working.yaml) | Identify the AM312 module revision, pin order and lens clearance. |
| [7.5 mm switch](../parts_source/electronic_switch_navigation_surface_mount_7_5_mm/working.yaml) | Identify the 7.5 mm navigation switch and map states and tabs. |
| [9.9 mm switch](../parts_source/electronic_switch_navigation_surface_mount_9_9_mm/working.yaml) | Identify the 9.9 mm navigation switch and map states and tabs. |
| [Roller encoder](../parts_source/electronic_switch_roller_encoder_through_hole_roller_encoder_switch/working.yaml) | Identify the roller encoder and check contact and retention drawings. |
