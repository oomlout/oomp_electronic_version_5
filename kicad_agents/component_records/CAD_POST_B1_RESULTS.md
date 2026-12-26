# CAD review results · 25 December 2026

All 143 post-B1 IDs were reviewed. Six now have complete catalogue CAD, including two from the earlier Terra session. The other 137 retain their restrictions. Across the original 178 retries, 41 are complete and 137 remain blocked.

[Combined contact sheet](POST_B1_CAD_CONTACT_SHEET.png) · [Next research pass](../TERRA_CAD_SWARM.md) · [Live queue](../../queue/terra_cad_review.csv)

## Before ordering or wiring

Check [A1](#a1) first. The tantalum listing points to 47 µF case B for a 4.7 µF case A entry. The INA228 pin list is reversed. The QT200H1201 backlight descriptions disagree on polarity. The yellow LCD reference points to a single LED. The live Xinglight pins agree with the inspected diagram but the suffix still needs confirmation. No purchasing, identity or wiring decisions were made for these parts.

## How to prioritise the 137 holds

* Resolve 19 identity or wiring conflicts in A. Get the owner to choose the intended product before renaming or replacing any order.
* Obtain package, assembly and optical evidence for 4 in B and 18 in C. Preserve approved partial assets.
* Resolve mating direction, tail limits, slots and orientation for 34 in D. Check lead form, state, polarity and clearance for 19 in E.
* Supply exact order, revision and application evidence for 19 in F and identify the actual products for 24 in G. A comparison part alone cannot establish the purchase.

These groups use the assigned investigation batch. The live retry command also groups by primary blocker and family. Local scratch paths below identify evidence seen during review. Reacquire missing files and compare hashes or revisions before relying on them.

## Releases

The plots show catalogue geometry. Each board still needs an assembly and electrical review. Check the stack-up, thermal design, stencil, solder mask and isolation as applicable.

### TPS5430DDAR · B2

[`electronic_ic_power_management_buck_converter_soic_8_ep_texas_instruments_tps5430ddar`](../../parts/electronic_ic_power_management_buck_converter_soic_8_ep_texas_instruments_tps5430ddar/data/kicad/contact_sheet.png)

TI SLVS632L physical pp3,23,35-37 DDA0008J TPS5430DDAR C9864. BOOT1, NC2/3, VSENSE4, ENA5, GND6, VIN7, PH8 modelled passive for switching-node current despite table I, grounded DAP9 solder to plane and tie to pin6. 1.55x0.60 at +/-2.7 pitch1.27. KiCad layer plots confirm EP 2.95x4.90 copper, 2.60x3.10 mask and paste, 100% exposed area. Stencil table 0.125 mm (annotation 0.127), qualify process. No drilled vias in master. Board must add thermal plane/vias and bypass parts, fill/plug/tent under paste per TI, verify thermal design. Local PDF SHA256 7b79bdb7b425c81987920c102d2c115647e510f4c4591fd1c5f9c54b2998b434. Exact guarded machine masters, independent contact CSV matches, two matching builds and KiCad plots inspected. No hand selection.

### TPS62067DSGR · B2

[`electronic_ic_power_management_buck_converter_wson_8_ep_2x2_texas_instruments_tps62067dsgr`](../../parts/electronic_ic_power_management_buck_converter_wson_8_ep_2x2_texas_instruments_tps62067dsgr/data/kicad/contact_sheet.png)

TI SLVS833E pp3,27-28 (official PDF SHA256 2d4b9c1f7ef236bd2d36408f967373b5893d72cdec9d0580cca73941259478c5) exact DSG WSON pin table, PG pin6 and GND EP9 verified. Reference 0.9 x 1.6 mm EP; two rounded 0.9 x 0.7 paste openings yield measured 87.2019% at 0.125 mm stencil, 0.2 mm web; 0.05 mm mask expansion. Thermal vias optional; if under paste fill, plug or tent per TI; board thermal design remains application-specific. Custom symbol and footprint actual contacts independently matched, native contact sheet inspected, two builds matched, web tables refreshed, exact-order and negative guard tests passed; no distinct hand footprint.

### ADS7128IRTER · B2

[`electronic_ic_converter_analog_to_digital_converter_wqfn_16_texas_instruments_ads7128irter`](../../parts/electronic_ic_converter_analog_to_digital_converter_wqfn_16_texas_instruments_ads7128irter/data/kicad/contact_sheet.png)

TI SBAS868A physical pp4,19,87-89 RTE0016C ADS7128IRTER. Confirmed 16 leads plus GND17, AIN/GPIO bidirectional, DECAP8 passive external 1 uF to GND, ALERT12 output defaults open drain with pullup or configurable push-pull. 0.60x0.24 R0.05 centres +/-1.4 pitch0.50. Exposed GND 1.68 square, 1.55 square R0.05 paste 85.0466% at 0.125 mm. Board thermal review required, fill/plug/tent any vias under paste. Local PDF SHA256 b1ae904a8bfbd24a4784faef41d818e1fe61da694de7545c40d8784ffdf4d180. Exact guarded machine masters, independent contact CSV matches, two matching builds and KiCad plots inspected. No hand selection.

### PRTR5V0U2F,115 · C3

[`electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115`](../../parts/electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115/data/kicad/contact_sheet.png)

Nexperia PRTR5V0U2F,115 Rev02 19-Feb-2009 via exact C478118 supplier link. Physical p2 Table3 IO1 pins 1/6 and IO2 3/4 common pairs, GND2 VCC5. Fig6 p8 bottom reflected once to component side, pin1 upper left. Table10 115 T1. Fig8 p9 reflow only 0.325x0.270 lands/paste at 0.675 centres pitch0.50 with 0.425x0.370 mask openings. Qualify 0.13 mask web and verify tape orientation against device before placement. Local PDF SHA256 5e5b4be6796a560a728d67840b5c0ba0181ddbbcf2e24090459744a99bb0f8f6. Exact guarded machine masters, independent contact CSV matches, two matching builds and KiCad plots inspected. No hand selection.

### TLP350(TP1,F) · C2

[`electronic_ic_optocoupler_gate_driver_optocoupler_sop_8_toshiba_tlp350_tp1_f`](../../parts/electronic_ic_optocoupler_gate_driver_optocoupler_sop_8_toshiba_tlp350_tp1_f/data/kicad/contact_sheet.png)

Toshiba TLP350 Rev 2.0 2025-10-23 official browser capture SHA256 20da7232f68a0aeeec378499b69bbf98be444d63fad9e0361a3d799f2340d9d0 pp2,13,18 identifies TP1 formed 11-10C401S and pin 1 NC, 2 A, 3 K, 4 NC, 5 GND, 6 VO, 7 NC, 8 VCC. Exact custom symbol and reference footprint: 1.6 x 1.5 mm lands, 8.7 mm row centres, 2.54 mm pitch, pin-one marked; independent source contact CSV matches all contacts. Application-specific creepage, isolation and reference-land assembly/stencil must be checked; no separate hand footprint. Two rebuilds produced identical KiCad asset hashes; actual contact sheet inspected, local web table refreshed; exact-order and wrong-master negative tests passed.

### SN74CBT3384APWRG4 · F1

[`electronic_ic_logic_10_bit_fet_bus_switch_tssop_24_texas_instruments_sn74cbt3384apwrg4`](../../parts/electronic_ic_logic_10_bit_fet_bus_switch_tssop_24_texas_instruments_sn74cbt3384apwrg4/data/kicad/contact_sheet.png)

TI SCDS004L physical pp1,11-12 PW0024A for SN74CBT3384A. TI 17-Mar-2017 addendum physical p5 explicitly lists SN74CBT3384APWRG4 PW24 NIPDAU reel 2000 matching APWR despite archive filename. C7150. Twenty passive bus terminals, active low enables 1 and 13, GND12 VCC24. Lands 1.50x0.45 R0.05 centres +/-2.90 pitch0.65, 0.05 NSMD. Qualify 0.10 mask web. Local PDF SHA256 aa2a0ff05b7dee7b3f9d313d35490fc36c47d9f1ff42614436aa831ea872fe2f. Exact guarded machine masters, independent contact CSV matches, two matching builds and KiCad plots inspected. No hand selection.

## Batch totals

| Batch | Review | Checked | Complete | Held |
|---|---|---:|---:|---:|
| [A1](#a1) | Correct dangerous catalogue mismatches | 5 | 0 | 5 |
| [A2](#a2) | Correct function and manufacturer in canonical IDs | 5 | 0 | 5 |
| [A3](#a3) | Resolve conflicting parts and package names | 9 | 0 | 9 |
| B2 | Reproduce TI exposed-pad recommendations | 3 | 3 | 0 |
| [B3](#b3) | Qualify WCH and Infineon exposed pads | 4 | 0 | 4 |
| [C1](#c1) | Recover semiconductor drawings | 8 | 0 | 8 |
| [C2](#c2) | Recover optical and isolation evidence | 7 | 1 | 6 |
| [C3](#c3) | Qualify specific land patterns | 5 | 1 | 4 |
| [D1](#d1) | Straight and bent headers | 11 | 0 | 11 |
| [D2](#d2) | Keyed IDC headers | 4 | 0 | 4 |
| [D3](#d3) | BOOMELE PH and XH | 8 | 0 | 8 |
| [D4](#d4) | Jing USB-A sockets | 6 | 0 | 6 |
| [D5](#d5) | Other connector views and termination | 5 | 0 | 5 |
| [E1](#e1) | Hongfa relays | 6 | 0 | 6 |
| [E2](#e2) | Fuses and holders | 5 | 0 | 5 |
| [E3](#e3) | Buzzers | 4 | 0 | 4 |
| [E4](#e4) | Lead forming and finished holes | 4 | 0 | 4 |
| [F1](#f1) | Confirm IC and transistor orders | 12 | 1 | 11 |
| [F2](#f2) | Confirm RF, GNSS and passive identities | 5 | 0 | 5 |
| [F3](#f3) | Identify switch options | 3 | 0 | 3 |
| [G1](#g1) | Identify generic sockets and connectors | 10 | 0 | 10 |
| [G2](#g2) | Identify generic passives, LED and transistors | 9 | 0 | 9 |
| [G3](#g3) | Identify generic sensors and controls | 5 | 0 | 5 |
| **All** | | **143** | **6** | **137** |

## Evidence and next checks by exact ID

### A1

**Correct dangerous catalogue mismatches**

- `electronic_capacitor_3216_avx_a_tantalum_4_7_micro_farad_16_volt`

  source Xiangyee CA45-B016K476T / C6387914 conflicts with 4.7 uF 3216 A ID; documented listing 47 uF 3528 B. No exact MPN hit in shared indexed PDF search. See kicad_agents/component_records/DISPLAY_RENDER_TAJ_RESEARCH.md. An adjacent exact AVX A-case entry exists, but that is not authorization to substitute it. Owner must choose identity before purchasing, polarity and geometry review.

- `electronic_ic_power_monitor_current_monitor_vssop_10_texas_instruments_ina228`

  tmp/terra_cad/sheets/ti_ina228.pdf physical p3, inspected, top view 1 A1, 2 A0, 3 ALERT, 4 SDA, 5 SCL, 6 VS, 7 GND, 8 VBUS, 9 IN-, 10 IN+. Current source is reversed. Manufacturer ordering suffix absent; DGS0010A geometry contrasts source package drawing (see DISPLAY_RENDER_TI_INA228_VSSOP10_EVIDENCE.md). Establish actual order, repair pins and geometry, independently validate official symbol, footprint and assembly.

- `electronic_led_1010_rgb_ws2812b_xinglight_1010rgbc`

  tmp/terra_cad/sheets/xinglight_1010.pdf physical p11 inspected; title XL-1010RGBC-WS2812B vs listed XL-1010RGBC-2812B. Diagram and table 1 DO, 2 VDD, 3 GND, 4 DI. Live working.yaml already has this order; latest_review and historical retry catalogue_pins incorrectly say it remains reversed. Solder pattern indicates 0.45 mm land height, 0.4 mm gaps, but no explicit land width; ±0.1 mm general tolerance. Need manufacturer suffix equivalence and fully dimensioned land or approved assembly basis; verify contacts, symbol, hand solder applicability.

- `electronic_display_tft_2_inch_240_x_320_pixel_ips_spi_12_pin_szhtc_qt200h1201`

  source PDF physical p5 inspected: QT200H1201 drawing, 12 contacts 0.8 mm pitch, pin 2 K and 3 A, diode schematic. Page 7 says LEDK positive and LEDA negative. Vendor or measured resolution required, plus flex connection method, orientation and connector/land pattern.

- `electronic_display_lcd_character_16_by_2_backlight_yellow`

  tmp/terra_cad/sheets/j164.pdf p1 confirms XL-1608UYC-06 is a 1.6 x 0.8 x 0.6 mm yellow SMT LED, not an LCD. Live source has no actual display order, pins or dimensions; historical dossier assumptions are stale. Obtain purchased module identity and manufacturer numbered electrical/backlight and mounting/connection drawing.

### A2

**Correct function and manufacturer in canonical IDs**

- `electronic_ic_interface_quad_lvds_line_driver_soic_16_texas_instruments_sn65lvds32dr`

  SN65LVDS32DR TI SLLS262R tmp/terra_cad/sheets/ti_sn65lvds32.pdf, SHA-256 59bfbaa6855befaf…; p5 actual numbered table and p29 exact SN65LVDS32DR SOIC D order inspected. Pins 1/7/9/15 are 1B/2B/3B/4B (inverting LVDS input), 2/6/10/14 are A (non-inverting), 3/5/11/13 are Y outputs; G4 enables HIGH; G/12 enables LOW; 8 GND; 16 VCC. Installed Interface:AM26LV32xD independently inspected: all 16 physical numbers and electrical roles match, including enable polarities (its supply label is VDD). The generator working_oomp_populate_ic.py:812 classifies the exact device as a line driver while the manufacturer identifies a quad receiver. Do not use an installed symbol's model identity as a substitute for this exact order. Hold: correct source taxonomy through a separate alias, queue and incoming-reference migration; then review actual receiver symbol identity, installed D0016A footprint and regenerate. Current guard/fallback restriction remains.

- `electronic_ic_logic_16_bit_registered_bus_transceiver_tssop_48_texas_instruments_sn74lvcr162245dggr`

  SN74LVCR162245DGGR TI SCES047E tmp/terra_cad/sheets/ti_sn74lvcr162245.pdf, SHA-256 a44e19188f4e863a…, physical p1 shows exact TSSOP DGG order, 48-pin top view, asynchronous operation, 26-ohm equivalent series resistors, and active bus hold. DIR1 pin1, DIR2 pin24, OE1/ pin48, OE2/ pin25; supplies VCC 7/18/31/42, GND 4/10/15/21/28/34/39/45, 32 bidirectional A/B bus pins; no clock or register. Hold is active regardless of OE/DIR; TI does not recommend bus external pull resistors. Existing generator working_oomp_populate_ic.py:873 instead says registered. KiCad 74xx:MC74LCX16245DT inspected all 48 numbers: data A0..A15/B0..B15 correspond TI 1A1..1A8/2A1..2A8 and respective B by index; supply and OE placement agree. DIR control semantics require separate confirmation before use; different device is not evidence of device equivalence. Hold: separate taxonomy/alias/reference migration; then complete 48-pin independent electrical comparison, exact-package footprint and tests. Preserve current restrictions.

- `electronic_transformer_surface_mount_usb_coilcraft_rfcmf1220100m4t`

  Walsin RFCMF1220100M4T Walsin RF filter catalogue parts_source/electronic_transformer_surface_mount_usb_coilcraft_rfcmf1220100m4t/walsin_rf_filter_catalog.pdf, SHA-256 08f5bebfd432ca37…, PDF p74 printed p71 visually identifies exact M4T 90-ohm common-mode filter, 2.5-ohm max and 200mA; nominal 2.00×1.20×1.00 mm, maximum 2.40×1.60×1.20 mm. Four terminals drawn without numbers, no winding endpoint mapping or PCB land recommendation on page. Existing name_short and manufacturer were already corrected to Walsin; ID still says transformer/Coilcraft. Official Coilank and SparkFun footprints number terminals differently; neither is evidence for Walsin winding map. Hold: obtain approval spec showing winding endpoints and qualified lands; verify terminal-to-symbol mapping and mechanical fit; handle taxonomy/aliases separately. Preserve restrictions, no inferred Coilcraft product.

- `electronic_ic_microcontroller_wifi_bluetooth_module_esp_12s_espressif_esp_12s`

  ESP-12S Elecrow-hosted Ai-Thinker manual tmp/terra_cad/sheets/esp12s_elecrow.pdf, SHA-256 1548c567c45fd496…, physical pp7–8: 16-pin top view 1 RST,2 ADC,3 EN,4 GPIO16,5 GPIO14,6 GPIO12,7 GPIO13,8 VCC,9 GND,10 GPIO15,11 GPIO2,12 GPIO0,13 GPIO4,14 GPIO5,15 RXD0,16 TXD0. P12 shows 2×8 lands at 2 mm pitch, 18.6 mm overall land span, 2.6×1.1 mm lands; says keep components and layout off antenna underside. There are contradictions: p6 table 18×20×3 mm, p11 text/table 16×17×3, p11 drawing 16×24 mm; p11 also has an ESP-07S figure caption despite ESP-12S. Manufacturer and MPN absent from purchased source. Exact pictured Ai-Thinker ESP8266 Wi-Fi module is not proven to be the unspecified Espressif Wi-Fi/Bluetooth catalogue entry. Hold: obtain actual purchased maker/order, authoritative reconciled outline/pad/antenna keepout and correct the classification via identity migration. Do not treat RF_Module:ESP-12E with six additional contacts as equivalent.

- `electronic_ic_microcontroller_wifi_bluetooth_qfn_33_5_mm_x_5_mm_espressif_esp8285h16`

  ESP8285H16 Espressif 2025.11 tmp/terra_cad/sheets/esp8285.pdf, SHA-256 dce7d19cb67c8ef9…; p6 family table H16=2MB, N08=1MB (both NRND). Physical p9 printed4 top view gives 32 perimeter and ground EP33, pin5 VDD_RTC NC (1.1V); p10 printed5 numbered functions; flash pins20–23 not recommended for other use. Physical p26 printed21 package table shows 5×5 nominal, 0.5 pitch, D2/E2 3.65–3.75 nominal 3.70 mm. cad_measure pads --master Package_DFN_QFN:QFN-32-1EP_5x5mm_P0.5mm_EP3.7x3.7mm --ep 33: one 3.7×3.7 EP copper 33, four 1.49×1.49 mm rounded aperture windows, paste 8.665799 mm² = 63.3002%, minimum bounding-box web 0.36mm, no drilled via. This package sheet is an outline, not a recommended stencil or approved paste process. The documented RF Bluetooth language concerns coexistence/interference mitigation and clock output, not an integrated Bluetooth transceiver. No exact source purchase order or exact KiCad symbol established. Hold: confirm H16 purchase versus N08 and correct catalogue Wi-Fi/Bluetooth classification; obtain a qualified QFN land/paste recipe and check all functions, numbering, thermal net and application layout.

### A3

**Resolve conflicting parts and package names**

- `electronic_ic_sensor_hall_effect_sot_23_5_silicon_labs_si7211_b_00_iv`

  Si7211-B-00-IV ID calls the part SOT-23-5 but source manufacturer/MPN fields are blank. Existing cited Silicon Labs Si721x Rev1.4 and current manufacturer selector say this order is SOT-23-3; magnetic selector guide says five-pin; the project symbol history refers to Si7201, not proof of this part. The shared search found no actual Si7211 datasheet in indexed local PDFs. Obtain purchased order/package photo, authoritative exact current pin table and manufacturer's resolution of contradictory published package; then plan migration if taxonomy changes. The past HTTP 403 is recorded in the live review.

- `electronic_battery_coin_cell_6_8_mm_maxell_ml414h`

  ML414H Visually inspected Seiko one-page PDF PFB0802EJM414-10A, SHA-256 9028353e629e5bda…: Seiko ML414H, rechargeable, 4.8mm diameter × 1.4mm, 3V, 1mAh; page lacks order-specific solder-tab drawing, terminal location and polarity. ID instead encodes Maxell and 6.8mm. SparkFun project footprint ML414H-IV01E is a candidate, not proof of purchase. Obtain invoice or component marked order, maker and welded-tab suffix and maker terminal/land drawing; do not infer it from bare cell diameter. Source already removed unsupported geometry and no assets are approved.

- `electronic_buzzer_surface_mount_mu_rata_mlt_8530`

  MLT-8530 Badge BOM and previously documented supplier link point to C94599 Jiangsu Huaneng MLT-8530, unlike Murata taxonomy. Existing originating project footprint has four lands including +, − and two dummy pads (centres x/y ±3.55mm), not an authoritative terminal/land drawing. Shared content scan has no searchable exact MLT-8530 match. Purchase record and maker drawing needed to prove C94599-to-Huaneng and dummy pad connections, polarity, land dimensions and sound-port clearance. Previous supplier URL returned 403. No approved CAD.

- `electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf`

  JST 4-position GH Visually inspected JST GH family PDF https://www.jst-mfg.com/product/pdf/eng/eGH.pdf physical pages 2–3, SHA-256 b1dcb317b6b9a4fb…. Four-position side-entry listed as SM04B-GHS-TB, 1.25mm pitch, B=8.25mm, with two reinforcement lands; pp2 layout is explicitly viewed from connector mounting surface with pin-one indicated. It does not establish ID's SM04B-GH-TF order or its interchangeability. Confirm purchased full manufacturer code, and for that actual code verify numbered pin orientation and metal hold-down geometry; preserve restrictions and avoid substituting the GHS-TB master on name similarity.

- `electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`

  RF coax The ID conflates I-PEX with Hirose-style U.FL-R-SMT-1. Visually inspected I-PEX MHF I catalogue physical pp13–14 SHA-256 94d4de7c148543a2…: p13 calls the 20279-001E-03 a three-pad receptacle; p14 recommends a three-land pattern and explicitly no ground, signal or resist in its hatched internal zone, metal mask thickness 0.12mm. This is evidence for I-PEX candidate only, not evidence that Hirose and I-PEX are interchangeable. Exact purchased manufacturer/order and associated land/keepout drawing remain required. No approved CAD.

- `electronic_crystal_2016_surface_mount_4_pin_26_mhz_20_pf_txc_nx3225gd`

  Crystal ID asserts TXC NX3225GD, 2016 4-pad 26MHz. Existing manufacturer research cites NDK NX3225GD as 3225, two-pad, standard range 7.98–12MHz; NDK allows special specs so frequency alone cannot disprove a candidate. Shared indexed search finds no NX3225GD PDF. Obtain actual physical device manufacturer, full code or purchasing evidence plus case-ground/resonator terminal drawing. Do not silently replace the identity or infer four-pad wiring from a different size.

- `electronic_led_1206_bottom_green`

  IN-S126ATG Inolux IN-S126AT series original physical page 1, Feb 2017, SHA-256 89eb2a9a6a4ff352…, explicitly says top-view; page 9 describes T as top mount and page 8 identifies IN-S126ATG green. p1 shows 1 cathode/2 anode, 3.2×1.5×1.1mm body and two 1.5mm square recommended lands on 3.2mm centres. Actual stock KiCad LED_1206_3216Metric measured with cad_measure pads: 1.25×1.75mm roundrect lands at centres x±1.4mm, y0. ID instead says bottom emitter; obtain owner selection of top IN-S126ATG versus a different bottom emitter. After identity decision evaluate contact and any cutout; do not approve incompatible orientation.

- `electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_e`

  OPSCO SK6812MINI-E Visually inspected OPSCO SK6812MINI-E-012 physical pp4–5 SHA-256 d78c60d7a163c7fd…. p4 says -012 internal code, 3.2×2.8×1.78mm package, 5.88mm lead span (general ±0.1mm), 1 GND 2 DIN 3 VDD 4 DOUT; p5 shows 1.8×0.82mm recommended lands. Source corrected pin functions already, but ID asserts 3535 and source purchase is unsuffixed SK6812MINI-E. Installed KiCad reverse-mount footprint measured: 1.35×0.82mm roundrect lands, centres x±2.725 y±0.75, each pad numbered once. Resolve 3535 versus OPSCO dimensions and confirm -012 is purchased order; quantify assembly fit and cutout from exact selected part. No inferred manufacturer/order substitution or release.

- `electronic_switch_tactile_through_hole_gt_tc026x_hxxx_lx`

  G-Switch GT-TC026 Visually inspected G-Switch Rev X1 2019-05-29 family PDF physical p1, SHA-256 7684ce76569eceb8…. It depicts surface-mount switch, 3.35±0.1mm square body, 3.95±0.05 span, 1.25×0.7mm four lands centred x±1.875, y±1mm; normally open, 1 and 2 common and 3 and 4 common. Exact X suffix selects force 90/180/250gf and height 1.5/2/2.5/3mm; generic family code and through-hole ID do not identify purchased option. Obtain order/desired device and actuator clearance; reconcile taxonomy, map all four terminals and qualify exact land before release.

### B3

**Qualify WCH and Infineon exposed pads**

- `electronic_ic_converter_usb_to_serial_converter_qfn_24_wch_ch342f`

  WCH CH342 datasheet SHA256 f4ce43f3fd3796b417adb13ec13c90eb908fc1f307a58537d65ccf7cf776ce35 p2 confirms CH342F QFN24 4 x 4 mm at 0.5 mm pitch, pin0 optional recommended GND while pin2 GND is mandatory. It provides no exposed pad dimensions, stencil or mask geometry; installed 4 x 4 mm 24-pin candidates have different EP sizes. Obtain the exact WCH package drawing and assembly recommendation before remapping pad0 to 25 and selecting a footprint; retain restrictions.

- `electronic_ic_converter_usb_to_serial_converter_qfn_16_3_mm_x_3_mm_wch_ch343p`

  CH343P: installed WCH QFN16 EP1.8 has 4 apertures and measured 62.2605% coverage. Package guide nominal EP does not qualify mask and paste; manufacturer or assembler process approval required. Exposed pin0 optional GND; pin2 GND mandatory.

- `electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9665`

  SLB9665: Infineon rev1.2 SHA 51d1e214d21e0256… p19; PG-VQFN-32-13 body5 square EP3.6+/-0.1, EP externally GND; recommended perimeter 0.7x0.25. Need VQ/XQ procurement suffix, stencil/via limits.

- `electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670`

  SLB9670: Infineon rev1.4 SHA 981b978c5b86d562… pp6-8; 14 NCI/VDD internally open but must tie VDD for compliance/forward compatibility; 29/30 must float, different from NCI; need suffix and stencil/via limits.

### C1

**Recover semiconductor drawings**

- `electronic_ic_logic_spdt_analog_switch_soic_8_vishay_intertech_dg419dy_t1_e3`

  DG419DY-T1-E3: Vishay 70051 Rev F j88.pdf p1, render j88_1.png: complete switch pins and input truth table established. DY lead dimensions and land drawing still required; verify symbol switch graphical sense.

- `electronic_diode_bridge_rectifier_kbl_mdd_microdiode_semiconductor_kbl608`

  Fresh inspection: MDD KBL6005-KBL612 Rev 2025A3, local j287.pdf SHA256 271ff5211b416247a03ccd2467e40bb32c516396edfc63db839ed2cbf059040a, p1 explicitly includes KBL608 and numbers 1+, 2 AC, 3 AC, 4-. Its rectangular lead width is 1.08-1.30 mm but the perpendicular lead thickness is not dimensioned. The maximum lead diagonal and finished-hole tolerance and assembly allowance remain unknown, so the 1.4 mm drilled candidate cannot be qualified. Obtain the missing lead cross-section and board hole limits; retain restricted state.

- `electronic_diode_tvs_array_sot_23_6_protek_srv054pt7`

  SRV05-4-P-T7: no authoritative exact-order pin or land document located; empty manufacturer field, C85364 association needs distributor confirmation. Obtain exact 6-pin functions, pin-1 and mechanical drawing.

- `electronic_ic_cpld_cpld_1270_macrocells_tqfp_144_intel_altera_epm1270t144c5n`

  Fresh inspection of Altera MAX II handbook j363.pdf: p5 Table 1-3 gives 116 user I/Os for EPM1270 TQFP-144 and Table 1-4 gives 0.5 mm pitch and 22 x 22 mm overall package area; p42 says the bank illustration is die-only and directs exact positions to the pin list or Quartus. P99 identifies 1270 logic elements, not the catalogue label of 1270 macrocells. This does not establish the numbered 144-contact supply, JTAG and bank mapping or body and lead tolerances. Obtain the exact T144 pin list and dimensioned package drawing; retain canonical ID and restricted state pending the terminology correction decision.

- `electronic_ic_driver_three_phase_gate_driver_soic_28_infineon_ir2136strpbf`

  IR2136STRPBF: j375.pdf p10 and ir2136_10.png show numbered SOIC contacts and unlabeled 17, 21, 25. P9 defines functions. Obtain package mechanical/land limits and high voltage clearance qualification; do not assume unlabeled pins are explicitly NC.

- `electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_dual_30_volt_5_amp_apec_advanced_power_elec_ap4953gm`

  AP4953GM: j626.pdf p1 and j626_1.png show dot by S1 and unnumbered terminals; interpreting standard SOIC pin order gives 1 S1, 2 G1, 3 S2, 4 G2, 5–6 D2, 7–8 D1, but this numbering is inferred, not explicitly printed. Exact numbered pin table and package dimensions/lands required.

- `electronic_transistor_so_8_mosfet_p_channel_enhancement_mode_dual_30_volt_6_9_amp_onsemi_fds4935bz`

  FDS4935BZ: j627.pdf p1 and j627_1.png prove numbered pin table 1 S2, 2 G2, 3 S1, 4 G1, 5–6 D1, 7–8 D2, including ESD gate diodes. on_fds4935bz.pdf p3 gives thermal copper conditions and says gate diodes are ESD only. SO-8 dimensions/land required.

- `electronic_ic_logic_16_bit_bus_transceiver_tri_state_ssop_48_300mil_texas_instruments_sn74lvch16245adlr`

  SN74LVCH16245ADLR: ti_sn74lvch16245a.pdf p3 full two-octet pin table, p16 exact DL order, pp22–26 DGG package only. DISPLAY_RENDER_TI_SSOP48_DL_EVIDENCE.md records nominal overall 15.88 x 10.35 mm from TI page but not footprint verification. Need DL package drawing, lead tolerances and lands, and group-labelled symbol.

### C2

**Recover optical and isolation evidence**

- `electronic_ic_optocoupler_gate_driver_optocoupler_soic_6_toshiba_tlp701_tp_f`

  Fresh visual inspection of Toshiba 2006-01-17 j466.pdf SHA256 e90f3f25bb71339a550d8fb16d2921cb186372521a6d43d061cf87fe860e80de p1: the illustrated 11-5J1 lead profile is bent, not straight; it shows 9.7 +/-0.3 mm span and 7.62 +/-0.25 mm shoulder width, and pins 1 A, 2 NC, 3 K, 4 GND, 5 VO, 6 VCC. The sheet does not link TP ordering to this formed profile or supply reference lands. Obtain the exact TP order and land drawing and validate application-specific board isolation and creepage before selecting CAD.

- `electronic_ic_optocoupler_phototransistor_output_optocoupler_dip_4_everlight_el817_b_f`

  Everlight EL817(B)-F JLC C5353 saved browser staging names exact order, DIP-4 wave solder; no row pitch, lead form or numbered pin drawing. Related EL817-G drawing identified by DISPLAY_RENDER_EVERLIGHT_EL817_DIP4_EVIDENCE.md cannot establish exact -F mechanics. Obtain exact -F manufacturer order drawing, confirm package and pinout before DIP defaults. No indexed exact document found.

- `electronic_photointerrupter_dip_4_everlight_itr8105`

  Everlight ITR8105 JLC C5116 staged product page lists DIP-4 wave solder slot phototransistor. No exact indexed drawing. Obtain A/K/C/E numbering, lead and slot orientation, tolerances and board holes for this order before release.

- `electronic_photointerrupter_dip_4_everlight_itr8402_a`

  Everlight ITR8402-A JLC C5117 staged product page lists DIP-4 wave solder slot phototransistor. No exact indexed drawing. Obtain A/K/C/E numbering, lead and slot orientation, tolerances and board holes for this order before release.

- `electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01`

  Fresh full-content search of 954 local PDFs found no LTR-507ALS-01 hit. The recorded Lite-On URL https://optoelectronics.liteon.com/upload/download/DS86-2013-0014/LTR-507ALS-01_FINAL%20DS.pdf was retried through approved Chrome staging and returned Missing PDF header; it is HTML rather than a validated drawing. Current source has no manufacturer or distributor record and an eight-number generic placeholder despite ch_6 taxonomy. Obtain exact Lite-On identity and valid manufacturer sheet to verify physical contact count, supply, bus, NC, optical face and lands; do not infer those from the placeholder.

- `electronic_ir_receiver_sip_3_36_khz_vishay_intertech_tsop4836`

  Fresh Vishay 82459 Rev 1.4 j532.pdf SHA256 20da6daf291af57c595966151089675358375b7e86c05f3ee66471d5433cb47c pp1,6: exact 36 kHz variant pin 1 OUT, 2 GND, 3 VS; stock TSOP32S40F reverses pins 2 and 3. Leads maximum 0.7 x 0.5 mm, 2.54 mm pitch. Installed Vishay_MOLD-3Pin has 0.9 mm holes, giving cad_measure bore only 0.01988 mm radial margin at zero offset before finished-hole and placement tolerances; lens reaches 4.3 mm from lead axis, beyond courtyard y=4.13. Develop the correct symbol and lens-aware footprint with a fabrication-qualified finished hole and assembly tolerance; retain restriction.

### C3

**Qualify specific land patterns**

- `electronic_ic_memory_spi_nor_flash_uson_8_winbond_w25q16jvuxiq`

  W25Q16JVUXIQ: Winbond W25Q16JV Rev D physical PDF page 67 tmp/terra_cad/sheets/w25q16jv_robu.pdf, SHA-256 97430b7ae9fc3758…: UX eight terminal 2x3, no EP, nominal .5 pitch; 2.9-3.1 x 1.9-2.1 body, contacts .20-.30 x .40-.50. Package reference JEDEC MO-220 but no land/stencil recommendation. Existing EP-bearing alternatives are inapplicable. Need authoritative UX land/stencil or a tolerance-qualified no-EP candidate; preserve guard/symbol and no separate hand option.

- `electronic_transistor_sot_363_6_bipolar_pnp_dual_general_purpose_40_volt_200_milliamp_cbi_mmdt3906dw`

  MMDT3906DW: CBI p1/3 local datasheet SHA-256 5304f7811d556f01…, two PNP: 1 E1,2 B1,3 C2,4 E2,5 B2,6 C1. Preserve approved stock machine SOT-363_SC-70-6: 1.025 x .350 lands at y -.65/0/.65; CBI e1 1.20-1.40 versus nominal 1.30 gives possible .05 outer-contact deviation, b .15-.35. Worst .35 contact at spacing extreme protrudes .05 beyond the land before assembly offset. Rectangular nominal overlap calculation with .15 width contact and .05 y offset returns .15 overlap but cannot qualify rounded lands or assembly tolerance. Need manufacturer land recommendation or documented placement/fab/fillet tolerance and keep retained machine approval.

- `electronic_ic_driver_darlington_array_soic_16_toshiba_uln2003afwg`

  ULN2003AFWG: Toshiba p1/2/10 tmp/terra_cad/sheets/toshiba_uln2003.pdf SHA 334493e6dc83a325…, p10 SOL16 lead .35-.49 width, GD&T position diameter .25 at MMC, 1.27 pitch. Stock KiCad SOIC16 lands are 1.95 x .60. At .35 width and .125 centre deviation the lead edge reaches .300, leaving no side margin in .60 pad before placement/fabrication; bonus positional tolerance may apply at narrower leads. Rectangular overlap is not a qualified solder process. Obtain Toshiba SOL16 land or side-fillet and placement/fab tolerance acceptance; retain guard. Output clamps and thermal power note verified p2.

- `electronic_ic_memory_spi_nand_flash_1_gbit_updfn_8_micron_mt29f1g01abafdwb`

  MT29F1G01ABAFDWB: Micron Rev H physical p59 local parts_source PDF SHA f42985953dcba264…: WB 8 +/- .1 x 6 +/- .1 mm, 8 square .40 +/- .05 terminals, 1.27 pitch, no EP. Prior source 6 x 5 is wrong; p10 pin table. Need WB land and stencil or tolerance-qualified process and correct source dimensions; do not select EP-bearing substitute.

### D1

**Straight and bent headers**

- `electronic_connector_header_1_27_mm_pitch_through_hole_50_pin`

  C3408: Supplier PDF PZ1.27-1xNA-1.5MM p1 SHA bbb833c6d58a2946…, image 0_1.png: table 50 = 63.50 body and 62.23 span at 1.27 pitch; nominal Ø0.70 PCB holes, 0.4-square post, unspecified .X +/-0.20. cad_measure bore at 0.60 square vs 0.70 finished gives -0.074264 mm radial clearance without offset. Obtain guaranteed max post and hole/assembly allowance; a custom 1x50 footprint remains necessary. Generic pin-one convention must be documented.

- `electronic_connector_header_1_27_mm_pitch_through_hole_dual_row_100_pin`

  C3409: BOOMELE Du Pont1.27 PDF p1 SHA c65bd6b4fb8080cb…, image 1_1.png, says poles 2–40, depicts 2-nA at 1.27x40=50.8 body and 49.53 span, and its row dimension reads 1.2 mm. It cannot establish the sourced 2x50 order, row centres or tolerances. Obtain exact drawing and hole/post limits.

- `electronic_connector_header_2_mm_pitch_through_hole_40_pin`

  C3411: PZ2.0-1xNA-L8.7MM p1 SHA efee925e75815641…: 40-size row 80 body, 78 span, 2 mm pitch, 0.50 square and Ø0.80 layout holes. General .XX +/-0.15 allows 0.65 square; cad_measure yields -0.059619 mm radial at 0.80 finished, zero offset. Request guaranteed post section or suitably qualified assembly hole.

- `electronic_connector_header_2_mm_pitch_through_hole_dual_row_80_pin`

  C3412: PZ2.0-2xNA-L8.7MM p1 SHA 68e7158c61f67af5… shows same size, 2 mm dual-row centres and 4.0 +/-0.1 body width. 0.65-square versus 0.80 gives -0.059619 radial. Measured KiCad PinHeader_2x40_P2.00mm_Vertical has pads 1 at (0,0), 80 at (2,78), 1.35 copper, 0.80 drill. Obtain guaranteed tail limits and finish-hole allowance; document assumed odd/even convention and confirm mating part before manufacture.

- `electronic_connector_header_2_mm_pitch_through_hole_40_pin_boomele_boom_precision_elec_2_0_1_40pfemale`

  C7243: Source PDF SHA 6b815c7dac908dfa… is incomplete (missing end marker), so prior page geometry cannot be newly validated. Exact capture source https://jlc-prod-smt.oss-eu-central-1.aliyuncs.com/smtDataManualFile/8588887319303114752-C7243.pdf; requested coordinator recapture. Staged JLC C7243 identifies 1x40 top female, 2 mm pitch, 2.8 tail and 4.3 insulator but no cross-section/offset. Obtain complete drawing, guaranteed tail section, finished hole and mate depth; retain restrictions. Approved browser recapture timed out without a completed PDF.

- `electronic_connector_header_2_mm_pitch_through_hole_dual_row_80_pin_boomele_boom_precision_elec_2_0_2_40pfemale`

  C7242: BOOMELE family SHA 84615f77d40e02ec… p2 YS drawing has protruding latch and its size table ends at 2x25 (A=48,B=50); its Ø0.7 +0.1/0 layout applies only to that illustration. It does not establish this 2x40 female. Obtain exact construction, key, tails, body and fit bounds.

- `electronic_connector_header_2_mm_pitch_through_hole_right_angle_dual_row_80_pin`

  C3407: Du Pont2.0 p1 SHA 1200324fb545564b… shows 2xnAW 2x40, 80 body and 78 span, 2 mm rows, nominal 0.50 square, two differently bent legs and 4.1 upper length, 1.4/2 and 4 mm dimensions; pin numbers and tolerances are absent. On 0.8 drill nominal diagonal leaves 0.04645 mm radial before errors. Need exact numbered mating/leg view or continuity, maximum tail, finished hole and setback/edge clearance.

- `electronic_connector_header_2_mm_pitch_through_hole_right_angle_40_pin`

  C3413: JLC browser capture C3413.json 2026-09-30 identifies BOOMELE 2.0-1*40PReverse bent pin, 1x40, 2 mm pitch, 2 mm insulator, square posts and wave assembly. It contains no datasheet URL, section, bend direction, PCB layout or carrier limits; full PDF content search found no exact hit. Obtain manufacturer reverse-bend drawing and check body projection, pin-one assumption, tail and finished fit.

- `electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_80_pin`

  C2333: PZ2.54-2xNA-11.4MM p1 SHA 3f5333e8ca90f7b8… row40: 101.60 body, 99.06 span, 2.54 pitch/rows, 0.64 square, Ø1.00 holes. General .XX +/-0.15 gives conservative 0.79-square, radial -0.058614 mm on 1.00 finished at zero offset. Need guaranteed post/hole tolerance or assembler-qualified alternative, and document generic odd/even numbering.

- `electronic_connector_header_2_54_mm_pitch_through_hole_right_angle_dual_row_80_pin`

  C3410: Du Pont2.54 p2 SHA 071c5f0e93328216… 2xnAW shows 2x40, 101.6 body/99.06 span, 2.54 pitch and 0.64 square, legs with 5 and 3 mm dimensions; no pin numbering or tolerances. Nominal post diagonal 0.905 on 1.0 finished gives only 0.04745 mm radial before errors. Need guaranteed tail and finished-hole limits, numbered mating/leg view and board-edge validation.

- `electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_6_pin_wurth_electronics_61030621121`

  Würth 61030621121: No exact local PDF page-content hit. Source removed unsupported conflicting 15.24x2.48 versus 7.62x5.08 mm geometry, and leaves blocked with exact URL https://www.we-online.com/components/products/datasheet/61030621121.pdf. Prior HTTP 403. Require actual six-contact mechanical and PCB layout drawing before accepting dual-row 2.54 SMT taxonomy, pad numbering or body dimensions.

### D2

**Keyed IDC headers**

- `electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_10_pin`

  C5665 — 2.54 mm 2×5 parts_source/electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_10_pin/datasheet.pdf, SHA-256 257e4a246b117a4a…, page 1, visibly inspected C5665.png: simplified 2xn family, range n=3..40, 2.54 mm grid, PCB hole nominal Ø1.0, pin square 0.64 mm, general unspecified-dimension ±0.05, key 4.5±0.1. The n=5 housing outer length is 20.30±0.5. The triangle is shown on the keyed wall but the drawing does not number the mating contacts or anchor it to terminal 1. Stock Connector_IDC:IDC-Header_2x05_P2.54mm_Vertical was measured with cad_measure: 10 pads, odd/even x=0/2.54, five rows to 10.16, plated nominal Ø1.0. Conservative max 0.69-square lead: nominal 1.0 mm round hole gives only +0.012096 mm radial clearance at zero offset; 0.95 finished hole gives −0.012904 mm. The latter is a conditional test only, if general ±0.05 is applicable to finished diameter. Obtain manufacturer numbered mating view and qualified minimum finished hole, maximum lead and positional stack-up before release; confirm purchased order really uses this family drawing.

- `electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_16_pin`

  C3406 — 2.54 mm 2×8 parts_source/electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_16_pin/datasheet.pdf, SHA-256 ea32c1e95c0811b6…, page 1, C3406.png, repeats the 2xn family above. The n=8 housing outer length is 27.92±0.5; measured stock IDC-Header_2x08_P2.54mm_Vertical 16 pads extend to 17.78 mm and nominal holes Ø1.0. Same 0.69-square and hole tolerance fit issue: +0.012096 mm radial for 1.0 finished, −0.012904 mm for 0.95 finished, both at zero offset. JLC prefix indicates 2×8 but raw purchasing string also says 2×5; obtain corrected exact supplier order, numbered mating face and qualified finished-hole/position limits, preserving raw purchase field until clarified.

- `electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_20_pin`

  C3405 — 2.54 mm 2×10 parts_source/electronic_connector_idc_box_header_2_54_mm_pitch_through_hole_dual_row_20_pin/datasheet.pdf, SHA-256 ce3f2a7666262e53…, page 1 C3405.png, drawing BX2.54-2xNA n=10: outer body A=33.02±0.3, 22.86 nominal span, 4.5±0.1 key, square pin 0.64, nominal Ø1.0 PCB holes. The general .XX tolerance is ±0.15, so a conservative max square 0.79 mm yields cad_measure bore −0.058614 mm radial against 1.0 mm round finished hole even at zero offset. The layout and mating view have no numbered pins. Raw purchase text has 2×10 prefix and 2×5 prose. Obtain explicit correct order, keyed numbered contact view, actual lead limits and finished-hole tolerance/assembly acceptance. Preserve raw purchase string pending identity resolution.

- `electronic_connector_idc_box_header_2_mm_pitch_through_hole_dual_row_10_pin`

  C5661 — 2.0 mm 2×5 parts_source/electronic_connector_idc_box_header_2_mm_pitch_through_hole_dual_row_10_pin/datasheet.pdf, SHA-256 cd85580a291258d4…, page 1 C5661.png: B-2-57 family, straight, 2×5 table: 8.00 pin span, 17.30±0.25 × 5.50±0.2 body, key 4.00, 0.50 square terminal, nominal PCB holes Ø0.80, 2.0±0.15 pitch; general .XX tolerance ±0.05. Conservative 0.55-square has only +0.011091 mm radial clearance in nominal Ø0.80 at zero offset; conditional 0.75 finished gives −0.013909 mm. Full drawing order fields encode plating, material, orientation, missing pin, color and sequence, whereas current supplier string does not establish full B-2-57 suffix. Sheet provides no numbered mating contact view. Obtain exact supplier suffix, confirm all 10 contacts present, keyed pin map and qualified finished-hole/position limits; 2.54 mm master does not match this grid.

### D3

**BOOMELE PH and XH**

- `electronic_connector_jst_ph_2_mm_pitch_through_hole_2_pin_boomele_boom_precision_elec_ph_2a`

  PH-2A C2319 Exact source p1 SHA256 160fd82c341104e6… shows two contacts, 2.00 +/- 0.05 pitch, 6.00 +/- 0.20 body, nominal 0.50 square tail, general unspecified-dimension tolerance +/-0.10, PCB holes 0.80 +0.10/-0.00. Conservative max 0.60 square versus minimum 0.80 circular bore yields radial clearance -0.024264 mm at zero offset via cad_measure bore; not an assertion all manufactured tails exceed bores. Installed KiCad JST_PH_B2B-PH-K_1x02_P2.00mm_Vertical has two 0.75 mm nominal drills at x=0,2. Source has no numbered key orientation. Obtain manufacturer confirmation of maximum tail dimensions and finished hole/placement allowance and numbered pin 1 relative to key.

- `electronic_connector_jst_ph_2_mm_pitch_through_hole_3_pin_boomele_boom_precision_elec_ph_3a`

  PH-3A C2320 Exact linked family sheet SHA256 8cbb87327e52f58c… p1 lists three contacts, 2.00 pitch, A=4, B=8 mm and nominal 0.5 mm tail width, but no tail tolerance, finished bore or numbered key. A different C2321 vertical series drawing SHA 06e8bdca1d335419… p1 lists PH-3A A=4, B=8, C=2.05, 0.50 +/-0.02 square tails and suggested 0.70 +/-0.10 bores, but same A/B dimensions alone do not establish applicability to C2320. Conditional 0.60 bore and 0.52 square lead have -0.0676955 mm radial margin at zero offset. KiCad B3B-PH-K has 0.75 mm nominal drills at x=0,2,4. Obtain applicable order-specific tolerances and keyed numbering.

- `electronic_connector_jst_ph_2_mm_pitch_through_hole_4_pin_boomele_boom_precision_elec_ph_4a`

  PH-4A C2321 C2321 wafer sheet SHA 06e8bdca1d335419… p1 lists A=6, B=10, pitch 2.00 +/-0.10, 0.50 +/-0.02 square tails and suggested component-side holes 0.70 +/-0.10. Worst listed dimensions yield -0.0676955 mm radial clearance at zero positional offset; even 0.75 finished versus 0.52 square gives only +0.0073045 mm before errors. KiCad B4B-PH-K has four 0.75 nominal drills and 2.0 mm pitch. Obtain exact finished-hole and position acceptance plus numbered keyed mating view.

- `electronic_connector_jst_ph_2_mm_pitch_through_hole_5_pin_boomele_boom_precision_elec_ph_5a`

  PH-5A C2322 Shared 8cbb... p1 names PH-5A, five contacts, A=8, B=12, 2.00 pitch. Alternate 06e8... series likewise lists A=8, B=12 and 0.50 +/-0.02 tails and 0.70 +/-0.10 suggested holes. Applicability of that revision to this purchase is unproven. KiCad B5B-PH-K has five 0.75 nominal holes at 2.00 pitch. Neither drawing identifies pin 1 relative to key. Obtain C2322 exact drawing, pin numbering and fit tolerances.

- `electronic_connector_jst_ph_2_mm_pitch_through_hole_right_angle_6_pin_boomele_boom_precision_elec_ph_6aw`

  PH-6AW C5662 Shared 8cbb... p1 lists PH-6AW, six contacts, A=10, B=14 and 2.00 pitch, and shows right-angle side profile, 3.4 +/-0.2 extension. It has no keyed numbered view, complete tail tolerances or right-angle PCB hole drawing. KiCad JST_PH_S6B-PH-K_1x06_P2.00mm_Horizontal has six 0.75 mm nominal drills at 2.00 pitch. Obtain order-specific 6AW board side drawing, mating clearance and tolerance; do not transfer vertical C2321's spec without proof.

- `electronic_connector_xh_2_5_mm_pitch_through_hole_3_pin`

  XH-3A C2316 Shared BOOMELE XH-nA SHA eee2a0b873b43c37… p1 lists XH-3A, XH-5A and XH-6A, pitch 2.50 +/-0.05, body B=10 mm, span A=5 mm for this order. 0.63 nominal square tails carry general +/-0.15 mm unspecified tolerance; worst-case 0.78 square in recommended minimum 1.00 bore gives -0.0515433 mm radial clearance, or -0.0765433 for 0.95, at zero offset. This is conservative, not proof of actual interference. Installed KiCad B3B/B5B/B6B-XH-A patterns have respectively 3/5/6 contacts at x=0:2.5:A with 0.95 nominal holes. Drawing does not establish pin 1 relative to latch or cross-vendor equivalence. Obtain specific tail tolerance, production hole/position limits and numbered keyed view for each order before release.

- `electronic_connector_xh_2_5_mm_pitch_through_hole_5_pin`

  XH-5A C2318 Shared BOOMELE XH-nA SHA eee2a0b873b43c37… p1 lists XH-3A, XH-5A and XH-6A, pitch 2.50 +/-0.05, body B=15 mm, span A=10 mm for this order. 0.63 nominal square tails carry general +/-0.15 mm unspecified tolerance; worst-case 0.78 square in recommended minimum 1.00 bore gives -0.0515433 mm radial clearance, or -0.0765433 for 0.95, at zero offset. This is conservative, not proof of actual interference. Installed KiCad B3B/B5B/B6B-XH-A patterns have respectively 3/5/6 contacts at x=0:2.5:A with 0.95 nominal holes. Drawing does not establish pin 1 relative to latch or cross-vendor equivalence. Obtain specific tail tolerance, production hole/position limits and numbered keyed view for each order before release.

- `electronic_connector_xh_2_5_mm_pitch_through_hole_6_pin`

  XH-6A C5663 Shared BOOMELE XH-nA SHA eee2a0b873b43c37… p1 lists XH-3A, XH-5A and XH-6A, pitch 2.50 +/-0.05, body B=17.5 mm, span A=12.5 mm for this order. 0.63 nominal square tails carry general +/-0.15 mm unspecified tolerance; worst-case 0.78 square in recommended minimum 1.00 bore gives -0.0515433 mm radial clearance, or -0.0765433 for 0.95, at zero offset. This is conservative, not proof of actual interference. Installed KiCad B3B/B5B/B6B-XH-A patterns have respectively 3/5/6 contacts at x=0:2.5:A with 0.95 nominal holes. Drawing does not establish pin 1 relative to latch or cross-vendor equivalence. Obtain specific tail tolerance, production hole/position limits and numbered keyed view for each order before release.

### D4

**Jing USB-A sockets**

- `electronic_connector_usb_a_through_hole_4_pin_right_angle_jing_extension_of_the_electronic_co_903_232a1011d10100`

  903-232A1011D10100 (C5393) SHA-256 841015121f3ab30b…. Contrary to the earlier queue description, its sheet does contain a PCB layout: four Ø0.9±0.1 contact holes, outside span 7.00±0.15, inside spacing 2.00±0.15, two Ø2.1±0.1 shell holes on 13.10±0.15 centres and 2.71±0.15 row offset. Body 13.60×14.40±0.15. The installed DS1095 master has shell centres 13.14 and drill Ø2.3; its drill exceeds the specified Ø2.1±0.1 recommendation. The source does not number signal holes or identify view direction, maximum tail cross section or shell electrical connection. Obtain numbered component-side drawing or continuity, tail tolerances, finished-hole/process qualification and shell connection.

- `electronic_connector_usb_a_through_hole_4_pin_right_angle_jing_extension_of_the_electronic_co_901_211a1021d10100`

  901-211A1021D10100 (C2346) SHA-256 d31e6600543eea24…. Four Ø0.9±0.1 contact holes, outside span 7.00, inner spacing 2.00; two Ø2.3±0.1 shell holes on 13.140±0.15 centres, 2.71±0.15 row offset. Body 14.10×14.40±0.15. DS1095 measurement gives signal drill 0.92, shell drill 2.3 and shell centres 13.14. But signal numbering, PCB view direction, max tail section and shell connection remain undocumented. Obtain numbered component-side view or continuity and qualified finished holes.

- `electronic_connector_usb_a_through_hole_8_pin_right_angle_jing_extension_of_the_electronic_co_907_111a1012d10200`

  907-111A1012D10200 (C2341) SHA-256 3df5097a74aa3f37…. Drawing labels each port 1–4 and rows 4–1, eight Ø0.92 contact holes, 2.60±0.15 row spacing, 7.00 outside span, 2.00 inner spacing. Four shell positions are 13.10±0.15 × 5.80±0.15 but only two are labelled Ø2.30. KiCad USB_A_CUI_UJ2-ADH-TH_Horizontal_Stacked has eight distinct numbered signal pads and four SH pads with 2.3 drills; signal row spacing 2.62 and shell centres 13.14×5.68. Obtain numbered component-side port-to-row mapping, diameters and commonality of all four shell holes, and lead/finished-hole acceptance. Repeated numbers on the manufacturer drawing do not justify joining the two ports.

- `electronic_connector_usb_a_surface_mount_4_pin_shenzhen_jing_tuo_jin_electronics_912121a2023s10100`

  912-121A2023S10100 (C42428) SHA-256 0d3ebb4d186d7223…. Drawing shows front board edge, 1.60 board thickness, four 1.00×1.60 lands, 7.00±0.05 outside span and 2.00±0.05 inside spacing; two 0.60×1.61 shell slots on 12.80±0.05 centres, 7.54 slot-to-signal-row, 1.45±0.05 blade width. Signal numbering, slot plating/shell electrical connection and blade thickness are not established. Obtain numbered view or continuity, qualified finished slots/plating and board-edge access.

- `electronic_connector_usb_a_through_hole_4_pin_jing_extension_of_the_electronic_co_902_131a1011d10100`

  902-131A1011D10100 (C2345) SHA-256 a774631bee84d3cb…. Front drawing identifies 1 VBUS, 2 D−, 3 D+, 4 GND, but the PCB drawing does not number holes or establish its view direction. Four Ø0.9±0.1 contact holes at outside span 7.00±0.15, inside spacing 2.00±0.15; two Ø2.1±0.1 shield holes at 14.00±0.15 centres, 2.71±0.15 offset. DS1095 shell centres 13.14 are 0.86 short and outside the specified range. Obtain component-side pin mapping or continuity, toleranced tail sections, finished-hole/process qualification and shell net.

- `electronic_connector_usb_a_through_hole_4_pin_right_angle_jing_extension_of_the_electronic_co_902_131a1021d10100`

  902-131A1021D10100 (C2344) SHA-256 7fe6a905df6e7d40…. Four Ø0.9±0.1 contact holes, outside span 7.00±0.15, inside spacing 2.00±0.15; two Ø2.1±0.1 shell holes on 14.00±0.15 centres, offset 2.71±0.15. Neither front nor PCB drawing numbers contacts or gives PCB view direction. DS1095 shell centres 13.14 fail by 0.86. Obtain component-side numbered view or continuity, toleranced tail sections, finished-hole/process qualification and shell connectivity independently of the A1011 variant.

### D5

**Other connector views and termination**

- `electronic_connector_terminal_block_3_81_mm_pitch_right_angle_4_pin`

  Kangnex 3.81 mm four-pole right-angle terminal block WJ15EDGRC-3.81-04P-14-00A, C7245. Source parts_source/electronic_connector_terminal_block_3_81_mm_pitch_right_angle_4_pin/datasheet.pdf, SHA-256 cf552cbd1a7a723e…, page 1, drawing Rev A 2024-03-10. It shows a nominal 0.8 mm square tail and nominal 1.4 mm round hole, but mating view numbering is not established. Applying the drawing's general &lt;=6 mm ±0.20 mm linear tolerance conservatively to both square axes gives a 1.0 mm maximum square diagonal and radial margin (1.4 - sqrt(2)*1.0)/2 = -0.007106781 mm before any hole tolerance or position error. This is a conservative risk calculation, not proof of interference; the drawing may intend a different manufacturing tolerance. Next action: obtain manufacturer confirmation of actual tail tolerances and finished-hole recommendation, numbered plug-face-to-PCB orientation, and plug mating clearance; then qualify the footprint against those values.

- `electronic_connector_terminal_block_5_08_mm_pitch_right_angle_2_pin`

  Kangnex 5.08 mm two-pole right-angle terminal block WJ2EDGRC-5.08-02P-14-00A, C3697. Source parts_source/electronic_connector_terminal_block_5_08_mm_pitch_right_angle_2_pin/datasheet.pdf, SHA-256 6198846504e7f0ec…, page 1, same revision date. Nominal 1.0 mm square tail, 1.6 mm round hole. Applying the same general tolerance conservatively to each tail axis yields maximum 1.2 mm square and radial margin (1.6 - sqrt(2)*1.2)/2 = -0.048528137 mm before hole tolerance or positional error. This is conditional, not proof of interference. Next action: obtain actual tail tolerance, qualified finished-hole recommendation, numbered plug-face-to-PCB orientation and mating clearance.

- `electronic_connector_dc_power_jack_through_hole_right_angle_boomele_boom_precision_elec_dc003_with_head_1_0`

  BOOMELE DC-003 jack C3791, supplier order DC003With head 1.0. parts_source/electronic_connector_dc_power_jack_through_hole_right_angle_boomele_boom_precision_elec_dc003_with_head_1_0/datasheet.pdf, SHA-256 2f64b4909a2ea66c…, p1, labels the illustrated jack DC-003A. The PCB top view shows terminal order 3, 2, 1, 2 mm pitch, three nominal 1.2 x 0.5 mm slots, two nominal 1.3 mm holes on 4 mm pitch, and hole-to-terminal axes 6 mm apart. The PIN table lists diameter options 1.0 and 1.3 but its selection row is blank. The supplier order names 1.0 but the drawing alone does not associate a specific variant with the table or prove plug-in/out switch states and plated slot tolerances. Next action: obtain exact C3791 manufacturer identity and centre-diameter confirmation, plug-in/out continuity measurements for all three terminals, and finished slot specification.

- `electronic_sensor_particulate_matter_module_bosch_bmv080`

  Bosch BMV080 Bosch BST-BMV080-DS000-12, tmp/terra_cad/sheets/bmv080.pdf, SHA-256 3127ed447f56d4fc…: p16 names compatible Molex 503566-1302, KYOCERA 046844713002846+, and Greenconn CFTD104-1302A001C2AD; p17 illustrates an example ZIF connection and opposite top/bottom flex numbering; p27 documents flex functions and pin 13 floating. It also gives 0.3 mm contact pitch and p16 bend radius &gt;=0.5 mm and angle -90 to +180 degrees. Next action: select an actual listed mating connector, obtain its authoritative numbering and board land pattern, translate each flex contact to the actual connector PCB pad including 13 floating, and check latch, mounting and sensor clearance. Do not equate sensor flex pin numbers to host board pads without validating the view.

- `electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073`

  SHOU HAN USB-C 2MD(073) C2765186. Exact part parts_source/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073/datasheet.pdf, SHA-256 d7402f97ab4b2e81…, p1 and p6. The recommended PCB view shows twelve grouped lands ordered left-to-right A1/B12, A4/B9, B8, A5, B7, A6, A7, B6, A8, B5, B4/A9, B1/A12. Four shell slots are 8.65 mm across and 4.20 mm between rows; indicated hole lengths 1.6 mm upper and 1.3 mm lower and outer pad lengths 2.3 and 2.0 mm respectively. The locating-hole centres are 5.78 mm apart. The rendered detail is usb_layout_close.png. The layout does not explicitly dimension the slot widths, signal pad width or length, locating-hole diameter, or board-edge placement. Next action: obtain a fully dimensioned manufacturer's recommended PCB land pattern including finished slots, locating holes, PCB edge and shield connection; verify the 16 contact to 12 land electrical mapping and compare the existing candidate footprint before approval.

### E1

**Hongfa relays**

- `electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jzc_33f_012_hs3_555`

  JZC-33F/012-HS3(555): manufacturer source SHA fa839f5a1c223dcb…, p2, shows 4 holes nominal 1.3 mm, but does not decode 3(555) or label the mounting diagram view. Do not transfer the independent JZC-32F suffix key to this family. Need exact order key, explicit terminal orientation and dimension/tinned-lead/hole tolerances.

- `electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jqx_105f_1_012d_1hs`

  JQX-105F-1/012D-1HS: JLC_C3631.yaml records a JLC product page identifying 12 V, SPST-NO and 32.3 x 27.1 mm. Neither the linked record nor the local PDF search supplies an exact manufacturer terminal and mechanical drawing. Need the exact manufacturer datasheet giving bottom-view terminal-to-contact mapping, placement, pin-section tolerances including tinning, mounting holes and body envelope. Contact form alone is not a physical pin map.

- `electronic_relay_through_hole_12_volt_coil_spdt_hongfa_hf32f_012_zs3`

  HF32F/012-ZS3: source SHA eddf34157a8bc2c1…, pp2-3: exact order key confirms 12 V and changeover. Bottom-view diagrams align visually with coil on left, common at upper right, NC at lower 1.5 mm offset left of common and NO 2.54 mm right of common. Diagram contacts are unnumbered and unlabelled, so independently confirm mapping or test exact relay continuity. Five nominal 1.3 mm holes, 7.6 mm row separation; body 18.4 x 10.2 mm nominal, general outline tolerance 0.4 mm. Hole-position tolerance stated ±0.1 mm. Need finished-hole and tinned lead/process clearance qualification; reflect bottom view once.

- `electronic_relay_through_hole_12_volt_coil_spdt_hongfa_hfd23_012_1zs`

  HFD23/012-1ZS: source SHA 69cf95d2eb67b815… p3 diagrams show bottom-view left upper NC, left lower NO, middle two coil and right two internally connected commons. Six nominal 1.0 +0.1/-0 mm holes on 2.54 mm grid; span 10.16 mm, middle is 2.54 mm from left pair. Maximum body 12.8 x 7.8 mm; require courtyard larger than this. Maximum untinned lead 0.7 x 0.5 mm; cad_measure bore reports +0.069883737 mm radial clearance with 1.0 mm hole and zero positional error. Drawing warns tin can increase lead size and recommended PCB holes should be adjusted to product, so finished-hole and tinned-lead/process allowance remains necessary. Reflect bottom view once; preserve isolation warning.

- `electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_hf49fd_012_1h11`

  HF49FD/012-1H11: source SHA 95964566a6179471… p2 establishes 1H normally open and 5.08 mm contact spacing. Maximum blade 1.1 x 0.5 mm diagonally exceeds nominal 1.2 mm hole. cad_measure bore gives -0.004152299 mm radial margin even at zero positional error before tinning. Need qualified maximum tinned section and finished-hole/process decision.

- `electronic_relay_through_hole_12_volt_coil_spst_no_hongfa_jzc_32f_012_hs3_555`

  JZC-32F/012-HS3(555): source SHA d99a5a0135a698e4… pp2-3 explicitly decodes 3 as AgNi, 555 as cadmium-free RoHS and 1H bottom view; four nominal 1.3 mm holes, 7.6 mm row and 12.7/2.54 mm longitudinal spacings. Need dimensional tolerances, maximum tinned lead, finished-hole and process evidence before approving a footprint.

### E2

**Fuses and holders**

- `electronic_fuse_2_8_x_7_1_mm_glass_plugin_disposable_littelfuse_0251_500nrt1l`

  Littelfuse PICO II 251/253, tmp/terra_cad/sheets/j339.pdf SHA256 58d62aa55fe468e9f342cc9103ca557cc0ea2070bf4409a3adc135e405529857 pp2-4: 251.500 is 0.5 A and NRT1L is axial tape-and-reel, not a bare cartridge; 2.8 mm max body diameter, 7.11 mm max length. The 0.64 mm wire table covers 0.62-10 A, not this 0.5 A order; bend spacing also absent. Obtain exact-order wire diameter and permissible board forming; preserve restriction and reflow warning.

- `electronic_fuse_3_6_x_10_mm_glass_plugin_disposable_xucheng_elec_3f_1000212000r1n`

  XC 3F family tmp/terra_cad/sheets/j340.pdf SHA256 c64e693ca0da8b4aabcd1d5635b2294dd5903beac3a4f32f2aad19bc078f80d2 pp1-2 depicts a leaded 11 +/- 1 mm by diameter 4 +/- 0.1 mm tube and nominal diameter 0.6 mm leads, but does not identify exact 3F.1000212000R1N or wire tolerance. The 2 mm bend item is a mechanical test, not recommended board pitch. Request the exact-order drawing and allowed lead forming before selecting a footprint; retain restrictions.

- `electronic_fuse_5_mm_square_plugin_disposable_xucheng_elec_5te_10002r1bt`

  XC 5TE family tmp/terra_cad/sheets/j341.pdf SHA256 db4e9fde16612fdf9b866b0e47cbc766966a0f8b80528ab1711e3018ed9d8d55 pp1,4,9 shows a radial T1A 250V fuse, 8.4 +/- 0.2 by 4 +/- 0.2 mm body and diameter 0.6 +/- 0.05 mm leads at 5 +/- 0.5 mm pitch. A 1 mm finished bore and maximum 0.65 mm lead with 0.25 mm relative pitch displacement yields -0.075 mm radial margin. Confirm exact order and approve forming or qualified larger holes including tolerances; preserve restriction and solder conditions.

- `electronic_fuse_5_x_20_mm_clip_fuseholder_xucheng_elec_5x20_environmentally_friendly_fuse_clip_socket`

  XC specification tmp/terra_cad/sheets/j343.pdf SHA256 da5eb27e00212eace008319d720e806a7f743590f948f125aa41baf3aaec88f0 pp1-2 identifies a single 9A.520SWG1 clip for a 5.2 x 20 mm fuse; the rectangular tail is 1.10 +/- 0.05 by 0.35 +/- 0.03 mm. C3130 sales quantity, pair spacing, finished slot clearance and fuse service envelope remain unspecified. Confirm one clip versus pair and provide placement/slot details; retain restriction.

- `electronic_fuse_5_x_20_mm_bracket_fuseholder_xucheng_elec_5x20_blx_atype_fuse_holder_xc_7`

  XC BLX-A tmp/terra_cad/sheets/j342.pdf SHA256 cff9e63bbc028dcdb29ba313f08fd1e56f56322d3974d61d2f63afd018698592 p2 shows 22 +/- 0.5 by 9.5 +/- 0.5 mm body and 1.5 +/- 0.2 by 0.35 +/- 0.05 mm tails, but no terminal centre distances or opening envelope and no XC-7 suffix. The 22 mm dimension is body length, not pitch. Obtain exact-order PCB layout, finished slot and cap clearance; retain restrictions.

### E3

**Buzzers**

- `electronic_buzzer_through_hole_jiangsu_huaneng_elec_hnd_3015b`

  HND-3015B C2881: tmp/terra_cad/sheets/j178.pdf SHA256 1cca7cbe45685a42… pp2,4. B spec: Ø30 ×15 mm, drawing on p4 explicitly identifies 3015A and depicts a wired, flanged buzzer. Missing authoritative B drawing and terminal/polarity and mounting, including whether PCB or offboard. Ask manufacturer for B drawing; do not transfer 3015A mechanical attributes.

- `electronic_buzzer_surface_mount_hydz_hyg9605b`

  HYG-9605B: parts_source/electronic_buzzer_surface_mount_hydz_hyg9605b/datasheet.pdf SHA256 e8b8b4f2732b8d41… p2. 9.6±0.3 square, + and − opposite contacts, 1.5±0.1 width; source lacks numbered contacts and recommended land pattern. Ask manufacturer for numbered mapping and qualified footprint, or establish reviewed engineering lands and explicit symbol mapping. test_hydz_hyg9605b_review.py protects against unproven numbering. Preserve sound-port and assembly constraints.

- `electronic_buzzer_through_hole_jiangsu_huaneng_elec_hnd_2310b`

  HND-2310B C2877: tmp/terra_cad/sheets/j176.pdf SHA256 e15c65a35948664f… p4 depicts Ø23 ×10, nominal Ø0.8 leads 15 apart, general ±0.3 and no polarity marker. Request exact manufacturer terminal polarity and PCB seating; no guessed + pin.

- `electronic_buzzer_through_hole_jiangsu_huaneng_elec_hnd_2319`

  HND-2319 C2878: tmp/terra_cad/sheets/j177.pdf SHA256 fce8519802c4ce89… p4 calls diameters 23 and 23.8 in opposing views, Ø0.8 leads 15 apart, general ±0.3, no polarity marker. Ask maker to resolve body diameter and terminal polarity.

### E4

**Lead forming and finished holes**

- `electronic_ntc_thermistor_through_hole_10_ohm_1_a_ruilon_ntc_10d_9`

  NTC10D-9 C3790: tmp/terra_cad/sheets/j579.pdf SHA256 0de6fb2e680c8839… pp2,7 specifies 10Ω/2A vs 1A catalogue ID. I-type leads are Ø0.75±0.1, F1 end spacing 7.5±1, F2 inner 5±1.5; max disk Ø11 ×5.5. Resolve purchased order and rating; establish approved mounting/lead forming and thermal clearance before footprint selection.

- `electronic_ntc_thermistor_through_hole_5_ohm_2_a_ruilon_ntc_5d_7`

  NTC5D-7 C5385: j579.pdf pp2,7 SHA256 0de6fb2e680c8839…, 5Ω/2A, I-type Ø0.55±0.1, F1 end spacing 5±1, F2 inner 3±1.5, max disk Ø9 ×5. cad_measure bore --hole 1 1 --lead 0.65 --offset 0.5 reports -0.325 mm radial margin under worst shared-centre 1 mm total pitch displacement; nominal 5 mm holes do not guarantee no forming. Obtain approved forming/assembly or qualified pattern and thermal-clearance requirements.

- `electronic_diode_bridge_rectifier_gbu_mdd_microdiode_semiconductor_gbu808`

  MDD GBU808 C3072: parts_source/electronic_diode_bridge_rectifier_gbu_mdd_microdiode_semiconductor_gbu808/datasheet.pdf SHA256 180b29044288d80c… p1 gives 4.8–5.3 pitch and 0.9–1.2 ×0.46–0.56 blade plus larger 1.65–2.03 feature. cad_measure bore --hole 1.6 1.6 --lead 1.2 0.56 --offset 0 returns +0.137882186 mm radial margin for blade alone, before pitch/hole tolerances and upper feature. Ask manufacturer recommended finished holes and whether feature enters the board at seating; preserve datasheet 75×75×1.6mm copper heatsink rating condition.

- `electronic_ic_power_management_voltage_reference_to_92_3_jiangsu_changjing_electronics_technology_co_ltd_cj431_ta`

  CJ431-TA C2080: family parts_source/electronic_ic_power_management_voltage_reference_sot_23_jiangsu_changjing_electronics_technology_co_ltd_cj431/datasheet.pdf SHA256 68a405075950c4b5… pp1,8,9. JCET document provenance distinct from catalogue JSCJ; TO-92 pin 1 REF, 2 A, 3 K, blade max .55×.51, 1.27 nominal pitch, tape drawing depicts spread leads with F1=F2=2.5; p8 0.80×0.70 are reference pads rather than holes. cad_measure bore --hole 0.75 0.75 --lead 0.55 0.51 --offset 0 returns -0.000033332 mm radial margin before tolerances. Confirm exact order manufacturer/lead form; qualify finished holes and assembly without assuming inline or formed selection.

### F1

**Confirm IC and transistor orders**

- `electronic_ic_audio_audio_player_so_16_my_semi_my1690x_16s`

  Shenzhen Maiyou MY1690X-16S Voice Module User Manual V1.1, tmp/terra_cad/sheets/my1690x.pdf, SHA-256 57b570bcb237651f…, physical pp3,12 visually checked. The p3 figure maps 3 GND, 5 3V3, 9 VCOM, 15 VPN; text calls 5 internal core LDO output, 1 µF bypass near chip and warns against joining another 3.3 V rail. P12 says pitch 1.15–1.39 mm, nominal 1.27, max body 10.30×4.15 mm; the cited range, if cumulative, is incompatible with assuming exact JEDEC pitch. ID's MY Semi has not been connected to Shenzhen Maiyou by purchase record. Next: obtain manufacturer association and an authoritative corrected pitch/land drawing; generate symbol preserving LDO and bypass warning.

- `electronic_ic_capacitive_touch_controller_controller_soic_8_infineon_cy8cmbr3102`

  Cypress/Infineon 001-85330 Rev Q, tmp/terra_cad/sheets/cy8cmbr3102.pdf, SHA 6a2ad6d86294751f…, physical p35 visually checked: CY8CMBR3102-SX1I is 8-SOIC, SX1 means package, and optional T tape/reel; 3002 is a different hardware-configured part. A currently generic record has no manufacturer/MPN. Next: link purchase to 3102-SX1I, review installed symbol's SCL/SDA and sensing/output roles; pin 7 doubles as reset at boot, pin 3 is regulator output with supply-mode bypass/strap. Preserve this electrical instruction on release.

- `electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e`

  parts_source/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e/datasheet.pdf, SHA ecc41f09b4299f51…, physical pp2–4 checked. P2 top diagram shows V3 pin 10 and MSOP-10 0.50 mm pitch, but the immediately following pin table anomalously prints NONE in the MSOP10 column for V3: do not rely on this table alone. P4 connects V3 to VCC for 3.3 V and requires local 0.1 µF bypass for 5 V; the existing power-out-only V3 symbol is unsuitable in one mode. The local WCH package guide p25 gives 3×3 body, 4.9 span, 0.5 pitch; stock recognized MSOP may use accepted default policy once confirmed. Next: confirm purchased E and obtain independent authoritative correction of the V3 10 versus NONE conflict, then mode-neutral symbol and supply notes.

- `electronic_ic_logic_io_expander_tssop_16_texas_instruments_pca9554pw`

  TI tmp/terra_cad/sheets/ti_pca9554.pdf, SHA a9d67b152f409386…. Physical p27 visually checked: PCA9554PWR, PWR.A and PWR.B are active PW/TSSOP-16 orders, same marking; source has neither full MPN nor BOM. P4 supplies pinout: INT13 active-low open-drain, SCL14 input, SDA15 bidirectional, VCC16; PW0016A example lands pp35–36. Next: obtain actual TI order/finish or documented equivalence, validate symbol VCC naming and use the approved PW layout.

- `electronic_ic_power_management_linear_voltage_regulator_dfn_8_diodes_ap7361c_3_3v`

  Diodes AP7361C DS37274 Rev 5-2 tmp/terra_cad/sheets/a135.pdf, SHA 9b64f49c5975b2ba…; physical pp2,20 visually inspected. Fixed Type E has OUT1, NC2/3/6/7, GND4, EN5, IN8; drawing shows 0.65 pitch, suggested perimeter lands 0.30×0.65, EP 2.35×1.60. Existing 3×3 P0.65 stock has 0.25×0.90 lands, EP 2.25×1.50; cad_measure pads --master Package_DFN_QFN:DFN-8-1EP_3x3mm_P0.65mm_EP1.5x2.25mm --ep 9 reports four rounded paste openings totaling 62.422% of stock EP (not 64.7% rectangle approximation). The centre pad is connected to ground but is unnumbered in the data sheet: if mapped to explicit 9 ensure symbol and copper share GND and independent checks. Next: purchased exact order, reviewed EP land and stencil/via recipe; never reuse 2 mm master.

- `electronic_ic_sensor_hall_effect_current_sensor_soic_8_allegro_acs712`

  Allegro ACS712 Rev22 tmp/terra_cad/sheets/acs712.pdf, SHA 21b345f7a98d3694…, p2 ordering guide and p15 visually checked. Current ranges 05B, 20A and 30A are distinct; source does not identify purchased range or suffix. P15 reference LC lands 1.75×0.65 mm, 5.60 mm row centres, 1.27 mm pitch. cad_measure stock SOIC-8 pads are 1.95×0.60 at ±2.475 mm (stock toe ±3.450 vs reference toe ±3.675); recommend exact layout rather than assuming equivalent land/clearance. Pins 1–2 IP+, 3–4 IP−, 5 GND, 6 FILTER, 7 VIOUT, 8 VCC. Next: identify range/suffix and design for current-path copper and required board isolation.

- `electronic_ic_sensor_hall_effect_sot_23_silicon_labs_si7201_b_06_iv`

  ID names Si7201-B-06-IV but source lacks manufacturer, exact MPN and sourcing; prior SiLabs manufacturer document access returned Access Denied. Central 955-PDF page search returned no Si7201 hit. Existing DISPLAY_RENDER_SILABS_SI7201_SOT23_RESEARCH.md cites 2.9×1.6 body, 2.75 span and 0.95 pitch but no accessible manufacturer pin table/order documentation. Next: accessible Si720x manufacturer sheet and BOM, confirm B-06 output type/polarity/axis and 3 pins, and resolve actual geometry before selecting SOT-23.

- `electronic_ic_logic_16_bit_bus_buffer_tri_state_tssop_48_texas_instruments_sn74alvc16244adggrg4`

  TI tmp/terra_cad/sheets/ti_sn74alvc16244a.pdf, SHA 1b491a14840b44fc…, p7 addendum visually checked: rows separately say 74ALVC16244ADGGRG4 and SN74ALVC16244ADGGR, each DGG/48, no combined SN74ALVC16244ADGGRG4; catalogue and C7127 use combined string. Existing documented TI exact-order endpoint 404, LCSC Access Denied. P13 DGG body 12.40–12.60×6.00–6.20, source already corrected. Next: TI/distributor evidence that combined code is valid/equivalent or owner-corrected MPN, not speculative replacement.

- `electronic_ic_logic_parallel_in_serial_out_shift_register_soic_16_nexperia_hef4014bt`

  Philips tmp/terra_cad/sheets/j439.pdf, SHA 36edbad8a56b1952…, physical p2 visually checked: HEF4014BT is 16-lead SO SOT109-1 and parallel enable is synchronous on rising CP. Existing 4021 alternative is asynchronous and cannot be reused without correction. Nexperia current products cite HEF4014BT,653 but supplier C6727 gives unsuffixed name, with no actual reel identity. Next: manufacturer suffix equivalence or exact label; produce reviewed 4014-specific synchronous symbol and check package.

- `electronic_ic_optocoupler_phototransistor_output_optocoupler_sop_4_toshiba_tlp185_gb_tplse`

  Toshiba TLP185(SE Rev4, tmp/terra_cad/sheets/j477.pdf, SHA 72f10abbb4a344b8…, physical pp1,9 visually checked: 11-4M1S is four leads in SO6 positions 1 anode, 3 cathode, 4 emitter, 6 collector. P9 shows 2.54±0.25 pitch, width (0.4) reference only, span 7.0±0.4; no recommended lands. Source and C7240 both truncate full (GB-TPL,SE order. Next: complete purchased ordering code, confirm SE option/GB rank, validate land tolerance and board-specific isolation/creepage; retain blank assets.

- `electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403`

  New exact-family discovery from central page search: tmp/terra_cad/sheets/a630.pdf, onsemi MMBT4403LT1/D Rev15 November 2026, SHA 1685fc6ec4b064f4…, physical pp1–2 rendered and read. P1 is -40 V/-600 mA SOT-23 case 318 style 6, pins 1 B, 2 E, 3 C; p2 lists MMBT4403LT1G 3000/reel and LT3G 10000/reel in same SOT-23 Pb-free, new -NC listed under development and S automotive separate. Correct previous statement that no local datasheet exists. Next: BOM or manufacturer evidence defining allowed omitted suffixes, and actual case 318 footprint/package drawing; do not silently substitute an order.

### F2

**Confirm RF, GNSS and passive identities**

- `electronic_crystal_smd_5050_8p_surface_mount_saw_resonator_made_in_china_ndr_420_315_8p`

  UBR NDR j283.pdf pp1-2 lists 315 MHz in several packages. Its 5x5 sketch marks 2/6 I/O, 4/8 case and odd positions empty, with no view or C2275 cross-reference. Obtain a C2275-specific frequency, numbered contact view and land drawing before mapping.

- `electronic_inductor_0603_10_micro_henry_taiyo_yuden_lbmf1608t100k`

  Taiyo Yuden LBMF1608T100K 2022-06-02 p1 gives 0.8 +/-0.2 mm body width, 0.45 +/-0.15 ends and no land specification. KiCad L_0603_1608Metric has 0.95 mm land width, allowing 0.025 mm overhang per side even centred. Confirm order and toleranced land or placement/fillet acceptance criteria.

- `electronic_sensor_gnss_module_u_blox_dan_f10n`

  u-blox UBXDOC-963802114-13074 R04 pp10-12 Tables 11/12 disagree on RXD (9 vs 21) and TXD (10 vs 20). Table 12 matches NEO-F10N UBX-23002117 R03 p9 instead. Obtain corrected DAN pinout, ordered suffix and 56-pad antenna integration layout before numbering.

- `electronic_sensor_gnss_module_u_blox_neo_f10n`

  u-blox UBX-23002117 R03 pp8-9,13,16 specifies 24 contacts, SAFEBOOT_N 1 via 1 kohm to TIMEPULSE 3 and up to 0.5 mm residual tabs. Verify NEO-F10N-00B purchase and compare lands and antenna clearance to integration manual UBXDOC-963802114-12193 including tabs.

- `electronic_antenna_3216_surface_mount_ceramic_yageo_ant3216ll00r2400a`

  Yageo ANT3216LL00R2400A V0 pp3-4 calls S1 feed and S2 soldering point only. Fig 3 is an evaluation layout. Obtain S2 electrical assignment and board-specific matching, edge and keepout guidance before selecting nets or lands.

### F3

**Identify switch options**

- `electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s`

  KiCad SW_DIP_SPSTx03_Slide_KingTek_DSHP03TS_W7.62mm_P1.27mm describes three independent switches on six pads, conflicting with the C&K DPDT ID. Get the purchased order, contact-state diagram and land pattern before assigning poles.

- `electronic_switch_tactile_surface_mount_ck_pts636`

  C&K PTS636 2020-10-07 pp1-4 shows F/J/G options and optional ground. J and G layouts at 4.3/5 mm use different land gaps (5.6 vs 6.2 mm). Verify actual height, lead form and grounding suffix against the purchased order and its own PCB drawing.

- `electronic_switch_tactile_surface_mount_alps_alpine_skr_k`

  Alps SKRK announcement p2 lists SKRKAAE010 and SKRKACE010 sharing 3.9 x 2.9 x 2 mm bodies but different forces. KiCad SW_Push_SPST_NO_Alps_SKRK cites SKRKAHE020. Identify the order and verify its contacts and lands against the 4.2 mm pad spacing.

### G1

**Identify generic sockets and connectors**

- `electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit`

  Friction socket source labels 9/10 detect. KiCad microSD_HC_Wuerth_693072010801 has only 1-8 plus SH, while Molex 104031-0811 has 1-10 plus SH. Verify the friction order's detect state, shell anchors and card insertion envelope from its drawing.

- `electronic_connector_micro_sd_push_push_micro_sd_external_pin`

  Push-push source repeats the friction 9/10 detect labels without a switch diagram. KiCad microSD_HC_Molex_104031-0811 and Wuerth 693072010801 differ in contact count and location. Get external-pin socket drawing with detect polarity, hold-downs and eject travel.

- `electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb`

  KiCad USB_Micro-B_Wuerth_629105150521 has four SH slots and two 0.8 mm NPTH, Molex 47346-0001 six surface SH pads. RocketScream nine-pin count does not fix shell geometry. Verify exact socket drawing, tab nets, holes and edge offset.

- `electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs`

  Source gives only 1-5 for TRRS. KiCad Jack_3.5mm_CUI_SJ2-3593D-SMT_Horizontal uses T/TN/R/RN/S, showing five terminals can mean switched TRS. Obtain plug-in/out continuity, two ring assignments and actual edge and land drawing.

- `electronic_connector_coin_cell_holder_through_hole_cr1220`

  KiCad Battery_Panasonic_CR1220-VCN_Vertical_CircularHoles puts pad 2 at (3.25,-2.45) mm with 1.09 mm holes. CR1220 denotes the cell alone. Obtain intended holder polarity, orientation, hole centres, finished sizes and removal clearance.

- `electronic_connector_gnss_header_2_mm_pitch_surface_mount_20_pin_plug_in_conn_02x10_gnss_plug_in_header`

  KiCad PinHeader_2x10_P2.00mm_Vertical_SMD has pin 1 at x=-2.085 mm and no pegs, PinSocket equivalent at +3.125 mm. Historical GNSS header mentions pegs. Confirm mating gender, orientation and peg layout before using odd/even numbering.

- `electronic_connector_header_1_27_mm_pitch_surface_mount_10_pin_socket_header_female_5x2_1_27_mm_smd`

  KiCad PinSocket_2x05_P1.27mm_Vertical_SMD puts pins 1/2 at x=+/-1.8 mm with 2.1 x 0.75 mm lands. Confirm vertical entry, mating clearance and this land convention for the generic 5x2 socket, then apply stock numbering if matched.

- `electronic_connector_jst_1_25_mm_pitch_surface_mount_6_pin_locking_jst_smd_1_25_mm_6_locking`

  KiCad JST GH SM06B-GHS-TB horizontal and BM06B-GHS-TBT vertical put anchors at y=1.35 and -1.4 mm respectively. Locking 1.25 mm alone cannot select either. Verify series, mate, entry direction, pin-one face and anchor pattern.

- `electronic_connector_sma_edge_mount`

  KiCad SMA_Samtec_SMA-J-P-H-ST-EM1_EdgeMount and SMA_Amphenol_132289_EdgeMount place ground rows at +/-2.825 vs +/-4.25 mm. Identify jack, PCB thickness and stackup, then check tab fit, board edge and RF launch.

- `electronic_connector_usb_c_surface_mount_12_pin_usb_c_12_pin_generic`

  KiCad USB_C_Receptacle_HRO_TYPE-C-31-M-12 uses 16 A/B labels on 12 distinct land positions plus four shield slots and two 0.65 mm NPTH. Verify ordered connector commoning, shell, peg and edge geometry and insertion clearance before adopting it.

### G2

**Identify generic passives, LED and transistors**

- `electronic_capacitor_6_3_mm_diameter_7_7_mm_tall_electrolytic_220_micro_farad_10_volt`

  working.yaml procurement_notes rejects KNSCHA RVT220UF10V67RV0037 at 6.3 x 5.4 mm. DISPLAY_RENDER_RVT_6_3MM_GENERIC_220UF_EVIDENCE.md cites Honor RVT1A221M0607 (C87859) as illustrative only. Check order for Honor, then verify the 6.3 x 7.7 case, polarity and CP_Elec_6.3x7.7 lands.

- `electronic_capacitor_8_mm_diameter_14_5_mm_tall_electrolytic_680_micro_farad_16_volt`

  oomp_matching_agent.py:155 maps EMZR160ARA681MHA0G here, yet DISPLAY_RENDER_GENERIC_680UF_16V_UNRESOLVED.md reports 8 x 10 mm SMD versus 8 x 14.5 in ID and 10 x 5 in source. Audit that alias against original BOM and measure actual case, mounting, pitch and polarity before choosing CAD.

- `electronic_capacitor_8_mm_diameter_6_5_mm_tall_electrolytic_220_micro_farad_10_volt`

  working.yaml rejects 6.3 x 5.4 KNSCHA. DISPLAY_RENDER_WURTH_8X6_5_220UF_10V_EXAMPLE_EVIDENCE.md gives illustrative 865090249008. Check order for this exact Wurth SMD can, then compare its polarity and land drawing with CP_Elec_8x6.5.

- `electronic_crystal_3225_surface_mount_4_pin_3_579545_mhz_20_pf`

  working.yaml shortens 3.579545 to 3.57954 MHz. jlc_house_parts/BACKLOG.md:822,840 C2195/C2237 are HC-49S. Confirm full frequency, 20 pF passive 3225 order, pins 1/3 and whether 2/4 are grounded or NC before selecting lands.

- `electronic_inductor_0806_2_2_micro_henry`

  oomp_matching_agent.py:45 maps dfe201612e_2r2m_p2 here despite 10 x 5 mm in working.yaml. Verify order DFE201612E-2R2M=P2 and drawing for actual case and terminals. Installed L_Murata_DFE201610P differs in series.

- `electronic_led_1205_rgb`

  project_fallback_candidates.json references SparkFun LED_RGB_1205_Bottom. working.yaml lists R/G/B/COM but omits common polarity. Verify order, emitting side, board aperture, pin numbering and common anode/cathode from exact drawing.

- `electronic_transistor_sot_23_bipolar_pnp`

  oomp_matching_agent.py:43 maps bare pnp, while line 35 maps MMBT4403 separately. Verify actual order and pads 2/3 against Transistor_BJT Q_PNP_BEC versus Q_PNP_BCE before adopting SOT-23.

- `electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode`

  oomp_matching_agent.py:44 maps bare nmos. KiCad Transistor_FET has Q_NMOS_GSD and Q_NMOS_GDS. Check order, source/drain assignment and body diode against exact device drawing before adopting SOT-23.

- `electronic_transistor_sot_363_6_mosfet_n_channel_dual`

  working.yaml cites Nexperia SOT363.pdf for 0.65 mm pitch only. oomp_matching_agent.py:36 maps bare nmos_dual. Obtain device order and verify both G/S/D maps, shared nodes and pin 1 against SOT-363_SC-70-6.

### G3

**Identify generic sensors and controls**

- `electronic_sensor_mq_6_pin`

  parts_source working.yaml names a six-pin MQ, no model. KiCad Sensor_Gas:MQ-6 / Sensor:MQ-6 has heater 2/5 separated by 9.50 mm, B 1/3 and A 4/6 with 1.00 mm drills. Confirm marked order and numbered bottom view against heater, sense pairs and maximum leads before lifting source block.

- `electronic_sensor_pir_3_pin_am312`

  parts_source working.yaml lacks module pin order. KiCad PinHeader_1x03_P2.54mm_Vertical spans 5.08 mm with 1.00 mm drills and gives no AM312 orientation. Obtain exact module revision and both-face drawing to verify pin 1, supply/output/ground sequence, tail fit and lens clearance before lifting source block.

- `electronic_switch_navigation_surface_mount_7_5_mm`

  working_oomp_populate_unmatched_extra.py:1277-1291 synthesizes five 0.70 mm squares with side centres at x +/-3.40 and y +/-1.875 mm, no common defined. Match exact 7.5 mm order to PCB view and check rest, four directions, centre, common or encoding and tabs.

- `electronic_switch_navigation_surface_mount_9_9_mm`

  working_oomp_populate_unmatched_extra.py:1277-1291 scales the same five-contact sketch to x +/-4.60 and y +/-2.475 mm with fifth at (0,-4.60). Obtain exact 9.9 mm order and board-side pad plan, verify common or encoding for all five actions, anchor lands and actuator clearance.

- `electronic_switch_roller_encoder_through_hole_roller_encoder_switch`

  working_oomp_populate_unmatched_extra.py:1279-1285 draws four terminals on 2.54 mm pitch. KiCad Device:RotaryEncoder_Switch has A/B/C/S1/S2 and EC11E-Switch has two MP slots. Verify exact roller order, shared return, clockwise phase, push continuity and mounting slot dimensions.
