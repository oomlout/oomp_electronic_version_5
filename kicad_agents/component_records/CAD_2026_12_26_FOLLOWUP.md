# Further CAD reviews · 26 December 2026

[All releases, physical limitations and outstanding holds](CAD_RELEASES.md) · [Master registry](../../config/kicad_reviewed_masters.csv) · [Approved subsets](../../config/kicad_review_decisions.csv)

The first batch added footprints to six library sets. Ten more parts have schematic symbols only. Two of the six full sets kept their earlier approved symbols. All 16 builds were repeated with matching asset hashes. The catalogue records retain the raw order names.

## Manufacturer drawings

The downloads below were inspected in Chrome or saved by Chrome and inspected locally. Links to JLCPCB use the product page because download addresses expire. SHA-256 identifies the reviewed PDF. Board-specific assembly checks remain with the designer.

### FDS4935BZ

The [onsemi product](https://www.onsemi.com/products/discrete-power-modules/mosfets/small-signal-mosfets/fds4935bz) lists case 751EB. [Datasheet](../../parts_source/electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_dual_30_volt_6_9_amp_onsemi_fds4935bz/datasheet.pdf) pp2–3 and [98AON13735G issue A](../../parts_source/electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_dual_30_volt_6_9_amp_onsemi_fds4935bz/case_751eb.pdf) p1 confirm the two gates and the drain pairs. Rotate the drawing clockwise for pin 1 at upper left. The body measures 4.90 × 3.90 mm. Use 1.75 × 0.65 mm lands on 1.27 mm pitch with 5.60 mm row spacing. Provide drain copper appropriate to the load. The minimum land pattern alone provides very little heat sinking.

- Data sheet · `c6fb97f364a6b9e31596a64b670725d08e84fbc75266aa782e3f0f3631060068`
- Case · `8c9c145bbf911fdf224a88e22a23e39876bd8e3867b8c36fb5371be30eae1d4d`

### AP7361C-33

[Diodes DS37274 Rev 5-2](https://www.diodes.com/datasheet/download/AP7361C.pdf) pp1, 2, 14, 17 and 20 · `9b64f49c5975b2baf2360248a75212599bde8bf083d315d936e4f1c93b2e1f92`

The approval covers the fixed 3.3 V Type E U-DFN3030-8 only. Verify the suffix before ordering. The proposed outer width C1 on page 20 is 2.35 mm. Three pitches of 0.65 plus 0.30 mm land width give 2.25 mm. The engineering pattern follows the pitch and individual land width. The unlabelled exposed-pad corner cut has no dimensions. The layout uses a nominal 1.50 × 2.25 mm rectangular pad and four KiCad-derived paste windows covering 62.422%. Ground both pin 4 and EP9. Check stencil, thermal vias and mask independently.

### CH340E

[Pinout and wiring in both supply modes](AP2112_RT9080_CH340E_CAD_EVIDENCE.md#wch-ch340e) · [WCH CH340DS1 v3.4](../../parts_source/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e/CH340DS1_v3_4.pdf) · [Browser record](../../parts_source/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e/CH340DS1_v3_4.capture.yaml) · `6a6922d3c4de2d4fc9b7fb2c938985d2bbd73cd381813f10e940b492baebb7c0`

Use the E diagram on page 1. Pin 10 is V3. The electrical type is passive so both allowed supply modes can be represented. The display model remains 0.1 mm taller than the nominal package drawing.

### TI ALVC16244A

[C7127](https://jlcpcb.com/partdetail/TexasInstruments-SN74ALVC16244ADGGRG4/C7127) lists Texas Instruments SN74ALVC16244ADGGRG4, TSSOP-48-6.2mm. [TI SCAS250O](https://www.ti.com/lit/ds/symlink/sn74alvc16244a.pdf) pp1, 7, 13–15 · `1b491a14840b44fcb44b2af34ccb72a3697bc50a5d66b447824420517a0fe0cf`

The TI addendum lists 74ALVC16244ADGGRG4 and SN74ALVC16244ADGGR separately. Both use DGG0048A, marking ALVC16244A, the same pinout and layout 4214859/B. This resolves the common CAD. Confirm the supplier order before purchasing. Outputs 1Y through 4Y are tri-state, with active-low enables at pins 1, 48, 25 and 24 respectively.

### ProTek SRV05-4-P-T7

[C85364](https://jlcpcb.com/partdetail/C85364) · [Datasheet](../../parts_source/electronic_diode_tvs_array_sot_23_6_protek_srv054pt7/datasheet.pdf) · [Browser record](../../parts_source/electronic_diode_tvs_array_sot_23_6_protek_srv054pt7/datasheet.capture.yaml) · `64ab9e1f57aa76f5ed46db5d7e59c1f210dbc5cdfcfffda2ac9800e83d16e97b`

ProTek 05150.R16 p7 defines the lead-free and tape suffixes. Page 1 shows IO1–4 on 1, 3, 4, 6 with GND at 2 and REF at 5. The KiCad symbol labels these rails VN and VP. The drawing on page 6 specifies inches as controlling. A through E are 0.028, 0.074, 0.037, 0.094 and 0.039 in. The rotated layout therefore uses 0.9906 × 0.7112 mm lands on 0.9398 mm pitch with 2.3876 mm across rows.

### Everlight EL817(B)-F

[C5353](https://jlcpcb.com/partdetail/EverlightElec-EL817_B_F/C5353) · [Datasheet](../../parts_source/electronic_ic_optocoupler_phototransistor_output_optocoupler_dip_4_everlight_el817_b_f/datasheet.pdf) · [Browser record](../../parts_source/electronic_ic_optocoupler_phototransistor_output_optocoupler_dip_4_everlight_el817_b_f/datasheet.capture.yaml) · `d9b52e28759df28e6ce862ab5ab5f449136e9ef467c90755c8d90f80db279f69`

DPC-0000046 Rev 20 pp1, 6–7 confirms anode 1, cathode 2, emitter 3, collector 4. B is the CTR rank. F is iron. The absent lead-form code means standard DIP-4. Both solder processes use KiCad DIP-4, 7.62 mm rows, 2.54 mm pitch, 1.60 mm pads and 0.80 mm drills. Free leads can spread to 9.50 mm. Check forming and actual tail fit after plating. Establish electrical clearance and isolation on the board separately.

## Schematic-only releases

The following JLCPCB descriptions were read in Chrome and checked against manufacturer, order and distributor code. These symbols have no footprint association. The unresolved questions prevent physical wiring or layout approval.

| Listing | Electrical evidence | Still needed |
| --- | --- | --- |
| [C3409](https://jlcpcb.com/partdetail/3810-1_27_250PPin/C3409) | 100 positions in two rows of 50, 1.27 mm | Exact 50-column drawing and contact numbering. The family drawing stops at 40. |
| [C3406](https://jlcpcb.com/partdetail/C3406) | 2 × 8 IDC at 2.54 mm | The raw order text also says 2 × 5. Check the purchased variant, key and mating face. |
| [C3405](https://jlcpcb.com/partdetail/C3405) | 2 × 10 IDC at 2.54 mm | The raw order text also says 2 × 5. Check the purchased variant, key and mating face. |
| [C5661](https://jlcpcb.com/partdetail/C5661) | 2 × 5 IDC at 2.00 mm | Order suffix, populated positions, key and mating face. |
| [C3634](https://jlcpcb.com/partdetail/4036-JZC_33F_012_HS3_555/C3634) | JZC-33F/012-HS3(555), 12 V single nonpolar coil, SPST NO | Numbered terminal view, load and clearance. |
| [C3631](https://jlcpcb.com/partdetail/4033-JQX_105F_1_012D1HS/C3631) | JQX-105F-1/012D-1HS, 12 V single nonpolar coil, SPST NO | Numbered terminal view, load and clearance. |
| [C2881](https://jlcpcb.com/partdetail/Jiangsu_HuanengElec-HND3015B/C2881) | HND-3015B active piezo, 12 V | B variant physical polarity and lead style. The A drawing shows wires. |
| [C2877](https://jlcpcb.com/partdetail/Jiangsu_HuanengElec-HND2310B/C2877) | HND-2310B active piezo, 12 V | Positive lead location and seating. |
| [C2878](https://jlcpcb.com/partdetail/Jiangsu_HuanengElec-HND2319/C2878) | HND-2319 active piezo, 12 V | Positive lead location and 23 versus 23.8 mm body dimension. |
| [C3790](https://jlcpcb.com/partdetail/4192-NTC_10D9/C3790) | NTC 10D-9, nonpolar 10 Ω thermistor | JLCPCB lists 1 A and 7.5 mm spacing, Ruilon lists 2 A. Check rating and actual lead form. |

The odd and even header columns, A1/A2 coil and 13/14 contact numbers, and buzzer +/− are schematic conventions. Do not assign physical terminals from them.

## Follow-up leads

- JLCPCB C5116 and C5117 showed product text without a downloadable manufacturer PDF in this session. Obtain the exact ITR8105 and ITR8402-A drawings.

## Second batch · five complete sets and three schematic symbols

All eight builds reproduced the first run's hashes. Seven new supplier drawings have browser capture records in the same directory as each PDF. The Bosch source was an existing cached manual.

| Device and drawing | Review and board constraints |
|---|---|
| Xinglight XL-1010RGBC-2812B [C5349953](../../parts_source/electronic_led_1010_rgb_ws2812b_xinglight_1010rgbc/datasheet.pdf), p. 11 | 1 DOUT, 2 VDD, 3 GND, 4 DIN. The package dot identifies pin 3. The fabrication marker identifies pin 1. The 0.45 mm square lands with 0.40 mm gaps use an engineering choice of width. |
| Huaneng MLT-8530 [C94599](../../parts_source/electronic_buzzer_surface_mount_mu_rata_mlt_8530/datasheet.pdf), pp. 2, 4 | Historical Mu Rata ID retained. Height is 3 mm nominal and 3.3 mm maximum. With the port to the right, positive is upper left and negative is lower left. The two remaining lands are isolated. |
| OPSCO SK6812MINI-E [C5149201](../../parts_source/electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_e/datasheet.pdf), pp. 4–5 | Reverse mount, 3.2 × 2.8 × 1.78 mm despite the historical 3535 ID. The KiCad footprint uses shorter lands around a 3.4 × 3.0 mm routed opening. Check router radius and placement tolerance. The centered maximum body has only about 0.029 mm radial corner clearance. |
| Infineon IR2136STRPBF [C2980](../../parts_source/electronic_ic_driver_three_phase_gate_driver_soic_28_infineon_ir2136strpbf/datasheet.pdf), pp. 9–10, 34, 36 | Wide SOIC-28. Leave blank positions 17, 21 and 25 open. The drawing does not explicitly designate them NC. Board design must establish high-voltage clearances. |
| XC 9A.520SWG1 [C3130](../../parts_source/electronic_fuse_5_x_20_mm_clip_fuseholder_xucheng_elec_5x20_environmentally_friendly_fuse_clip_socket/datasheet.pdf) | One end clip with two common pin 1 tails. Engineering pattern uses 1.8 mm drills in 2.8 mm lands on 4.8 mm centers. Place two independent clips and verify spacing and removal access on the board. |

### Schematic only

- Bosch BMV080, BST-BMV080-DS000-12, pp. 16–17 and p. 27 table 11. The symbol follows the sensor flex. Float pin 13. Map the host connector separately. The [recipe](../../config/kicad_custom/electronic_sensor_particulate_matter_module_bosch_bmv080.yaml) records the cached manual's checksum. Its original download URL is unverified.
- XC BLX-A holder [C3131](../../parts_source/electronic_fuse_5_x_20_mm_bracket_fuseholder_xucheng_elec_5x20_blx_atype_fuse_holder_xc_7/datasheet.pdf), p. 2. The two terminal numbers are logical. Check XC-7 identity, body envelope, lead pitch and lid travel. The 22 ± 0.5 mm callout near the leads is ambiguous.
- CJ431-TA [C2080](../../parts_source/electronic_ic_power_management_voltage_reference_to_92_3_jiangsu_changjing_electronics_technology_co_ltd_cj431_ta/datasheet.pdf), p. 1. Pin 1 is REF, 2 anode and 3 cathode. This record is the TO-92-3 device. The separate SOT-23 entry is unrelated. Resolve Changjing versus Changjiang and confirm lead forming and hole size before assigning a footprint.

## Third batch · one complete set and thirteen schematic symbols

All fourteen builds reproduced their asset hashes on a second run. The [release register](CAD_RELEASES.md) links to each preview and records the remaining checks.

### G-Switch GT-TC026X-HXXX-LX

The [manufacturer drawing](../../parts_source/electronic_switch_tactile_through_hole_gt_tc026x_hxxx_lx/g_switch_gt_tc026x_drawing.pdf), X1 dated 29 May 2019, p. 1, specifies **surface mount**. Keep the historical through-hole ID for references. The four 1.25 × 0.7 mm lands are centred at x ±1.875 and y ±1 mm. In top view, physical contacts 1 and 2 share logical pad 1. Contacts 3 and 4 share pad 2. The PCB pattern is common to the listed variants. Check the force suffix and actuator height of 1.5–3 mm before ordering.

### Schematic only

| Part | Scope and outstanding checks |
|---|---|
| Jing C2341 stacked USB-A | Two independent ports. Treat all four shell tabs as potentially common. Verify port order and tab continuity. |
| easyC | Four passive contacts. Confirm orientation and bus wiring. SM04B-GHS-TB does not establish the identity of SM04B-GH-TF. |
| U.FL and SMA edge launch | Two distinct entries with logical centre and shield connections. Check U.FL versus I-PEX identity. Verify SMA board thickness and RF launch. |
| C&K PTS636 | Normally open momentary contact. Verify lead and grounding options. |
| Friction and push-push microSD | Two entries. Verify switch state and physical pin mapping for the separate detect pair 9 and 10. |
| RocketScream Micro USB | The logical shield represents project contacts 6–9. Check shell continuity and mating interface. |
| CR1220 holder | Two logical cell contacts. Confirm polarity and mounting. |
| APEC AP4953GM [C6193](../../parts_source/electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_dual_30_volt_5_amp_apec_advanced_power_elec_ap4953gm/datasheet.pdf), p. 1 | Keep each drain pair on its own common net. The drawing labels functions without a numbered top view. |
| [MY1690X-16S](MY1690X_16S_CAD_EVIDENCE.md) | Keep pin 5 off external supplies. Bypass pins 5, 9 and 15 separately. Verify supplier identity and pitch tolerance. |
| Yageo ANT3216LL00R2400A | Page 3, table 3 identifies S1 as feed and S2 as a soldering point. Neither a ground nor an NC assignment is established for S2. Review the RF layout independently of the evaluation circuit. |
| 3225 crystal | Preserve 3.579545 MHz in display and search text. Two logical electrodes only. Check the four-pad map and case connections. |

### Outstanding browser research

No drawings were captured from these attempts. Würth required human verification for 61030621121. Candidate Everlight and DigiKey links for ITR8105 and ITR8402-A returned 404. LiteOn rejected the LTR-507ALS-01 request and Silicon Labs denied access to the Si720x and Si721x files. These outcomes apply to the tested URLs only.

### DAN-F10N revision check

The [u-blox production sheet](https://www.u-blox.com/sites/default/files/documents/DAN-F10N_DataSheet_UBXDOC-963802114-13074.pdf) downloaded through Chrome is R05 dated 18 November 2026, SHA-256 `a3268a2a9278aec4c5147aa2ee6dc6af8706a7b9625dc8e57576859b4357dfa2`. It covers both DAN-F10N-00B-00 and DAN-F10N-01B-00. The conflict from R04 remains. Table 9 on pp. 10–12 assigns RXD/TXD to 9/10, TIMEPULSE to 20 and GND to 21. Table 10 on p. 12 lists RXD/TXD on 21/20.

## Fourth batch · two complete sets and fifteen schematic symbols

### Complete CAD

- **DAN-F10N-01B-00 only.** The [integration manual R03](../../parts_source/electronic_sensor_gnss_module_u_blox_dan_f10n/integration_manual.pdf) Table 1, pp. 7–9 supports [data sheet R05](../../parts_source/electronic_sensor_gnss_module_u_blox_dan_f10n/datasheet.pdf) Table 9. The [SparkFun U6 schematic](https://docs.sparkfun.com/SparkFun_GNSS_DAN-F10N/assets/board_files/schematic.pdf) corroborates UART 9/10. This resolves the earlier hold for that revision. Verify the order before use. Follow the manual pp. 71–74, Figures 19–22 for 56 outer contacts and 44 ground lands on EP. Check the centred stencil reductions separately. The 21 mm square courtyard does not reserve the 10 mm RF clearance or 70 mm square ground plane. Review ground vias, routing, signal transitions, panel tabs and stencil thickness with the assembler.
- **Alps Alpine SKRK.** The [series catalogue](../../parts_source/electronic_switch_tactile_surface_mount_alps_alpine_skr_k/skrk_series.pdf) update 2510, drawings 1 and 2, shows the same normally open switch and PCB pattern for SKRKAHE020, SKRKAEE020 and SKRKAGE020. Stock KiCad pads measure 0.8 × 2 mm at X ±2.1 mm. Retain the indicated central solder resist. Confirm actuator, force and height by suffix. A historical project substitute from another manufacturer needs its own review.

### Electrical subsets

These releases carry no footprint. The evidence notes in the [release table](CAD_RELEASES.md) specify the checks for each one.

| Part | What the symbol covers |
| --- | --- |
| Everlight ITR8105 and ITR8402-A | JLCPCB [C5116](https://jlcpcb.com/partdetail/C5116) and [C5117](https://jlcpcb.com/partdetail/C5117) identify four-terminal transistor-output slot sensors. A/K and C/E name functions. Check physical lead order against the exact drawing. |
| RFCMF1220100M4T | [Walsin RF catalogue](../../parts_source/electronic_transformer_surface_mount_usb_coilcraft_rfcmf1220100m4t/walsin_rf_filter_catalog.pdf), PDF p. 74. Two coupled paths. Verify terminal numbering, winding orientation and signal pairing. |
| SOT-23 PNP, SOT-23 NMOS and SOT-363 dual NMOS | Generic functions only. The dual symbol requires two independent transistors. Check the order and internal links. |
| AM312 | [HC-SR312 reference](../../parts_source/electronic_sensor_pir_3_pin_am312/hc_sr312_reference.pdf), p. 1 and [Adafruit 4871](https://www.adafruit.com/product/4871). Three logical connections. Check module variant, header orientation and lens clearance. |
| Six-terminal MQ | Hanwei [MQ-2](../../parts_source/electronic_sensor_mq_6_pin/hanwei_mq2_reference.pdf) and [MQ-5](../../parts_source/electronic_sensor_mq_6_pin/hanwei_mq5_reference.pdf), p. 1 Figures 1–2. Two contacts per sensing electrode plus heater ends. No model or heater drive selected. |
| Würth 61030621121 | Six passive contacts according to the catalogue. Verify the pin-one view and numbering before assigning the physical connector. |
| QT200H1201 | [Surenoo manual](../../parts_source/electronic_display_tft_2_inch_240_x_320_pixel_ips_spi_12_pin_szhtc_qt200h1201/datasheet.pdf), pp. 5 and 7. BL2? and BL3? are passive. Resolve contradictory polarity before applying power. Verify flex connection and orientation. |
| ML414H and NX3225GD | Rechargeable cell and resonator functions only. Confirm maker, package, terminals, charging or load requirements and actual order. |
| Green LED and RGB LED | IN-S126ATG is top emitting despite the historical bottom ID. The generic RGB common polarity remains unknown. Confirm emission, current, pad order and aperture. |
| ESP-12S | [Ai-Thinker manual](../../parts_source/electronic_ic_microcontroller_wifi_bluetooth_module_esp_12s_espressif_esp_12s/esp12s_reference.pdf), PDF pp. 7–8 Figure 2 and Table 2, [hosted by Elecrow](https://www.elecrow.com/download/ESP-12S_User_Manual.pdf). The symbol covers that 16-contact Wi-Fi module. The legacy ID retains the old Bluetooth wording. Resolve the dimensions on pp. 6 and 11, antenna clearance and ordered module before layout. |

## Fifth batch · one complete set and thirteen schematic symbols

### Intel/Altera EPM1270T144C5N

[JLCPCB C5358](https://jlcpcb.com/partdetail/IntelAltera-EPM1270T144C5N/C5358) and the [MAX II handbook](../../parts_source/electronic_ic_cpld_cpld_1270_macrocells_tqfp_144_intel_altera_epm1270t144c5n/max_ii_handbook.pdf) identify the T144 package and 1,270 logic elements. See PDF pp. 5, 42 and 99, Tables 1–3 and 1–4 and Figures 2–23 and 6–1. The historical ID retains the word macrocells.

The two units of KiCad `CPLD_Altera:EPM1270T144` have 116 I/O, 24 supply and ground pins and four JTAG pins. All 144 pad numbers, positions, sizes, shapes and layers in `Package_QFP:TQFP-144_20x20mm_P0.5mm` matched those of the symbol's default LQFP pattern. The handbook lacks an independent numbered pin table. Verify assignments with the T144 Pin Planner in Quartus before fabrication.

### Schematic only

Check each physical terminal against the ordered part. The reference circuits below establish signal roles only. They come from the sibling project catalogue under `parts/<project>/data/original/kicad_file.kicad_sch` and `kicad_file.kicad_pcb`. No board footprints were imported.

| Entry | Evidence and limits |
| --- | --- |
| BOOMELE C3791 | [DC-003A drawing](../../parts_source/electronic_connector_dc_power_jack_through_hole_right_angle_boomele_boom_precision_elec_dc003_with_head_1_0/datasheet.pdf), p. 1 lower right. Centre and sleeve numbering differs from the KiCad default. P, S and SW denote centre, sleeve and switched contact. Verify continuity, diameter and plated slots. |
| NDR 420 315 8P | [C2275](https://jlcpcb.com/partdetail/Made_inChina-NDR_420_3158P/C2275) and [NDR series](../../parts_source/electronic_crystal_smd_5050_8p_surface_mount_saw_resonator_made_in_china_ndr_420_315_8p/ubr_ndr_series.pdf), p. 2, 5 × 5 mm SMD. Positions 2 and 6 are electrodes, 4 and 8 are case returns. Odd positions are vacant. Verify frequency, exact suffix and drawing view before mapping. |
| Yellow 16 × 2 LCD | [HD44780U](../../parts_source/electronic_display_lcd_character_16_by_2_backlight_yellow/hd44780_controller_reference.pdf), p. 8 establishes control and data functions only. KiCad HY1602E and WC1602A put the backlight at 1/2 and 15/16 respectively. The symbol uses named logical terminals for a parallel interface. Check module identity, order, contrast and LED drive. Excludes serial backpacks. C965802 remains rejected. |
| 4.7 µF 16 V A-case tantalum | Polarized symbol only. [C6387914](https://www.lcsc.com/product-detail/C6387914.html) is a 47 µF 3528 B-case part. The incorrect supplier match was removed. The AVX illustration does not establish an order code. |
| Si7211-B-00-IV and Si7201-B-06-IV | Soldered analog and digital Hall breakouts, U1. Both use VDD, OUT and GND at 1, 2 and 3. The analog project reuses a digital library entry. The old five-pin description is unreliable. Verify both packages independently. |
| LTR-507ALS-01 | Soldered light sensor U2 has eight logical terminals. AG, LG and VL refer to AGND, LEDGND and VLEDC. Confirm the package and pin map. |
| DSHP03TS-S | Soldered ACS712 30 A, K3. Three independent SPST switches. Stock pairs 1–6, 2–5, 3–4 differ from project pairs 1–2, 3–4, 5–6. The old C&K DPDT description is unverified. |
| 7.5 mm and 9.9 mm switches | SparkFun Qwiic Navigation Switch has five actions and one return. Two mechanical tabs are omitted. Qwiic Directional Pad has five actions and five returns tied to ground on the board. |
| Roller encoder | SparkFun Roller Encoder Breakout grounds C and S2 separately. Five functional terminals describe the encoder and switch, excluding the board header. |
| 3.5 mm TRRS | SparkFun MY1690X and ADE7953 circuits use tip, ring 1, ring 2 and sleeve. Only the unswitched interface is covered. |
| USB-C 12-pin | Electrolama OSHCamp23 badge has 12 signal lands with paired power and ground. The stock symbol has 16 logical contacts and shield. Confirm internal commoning and shell connections. |
