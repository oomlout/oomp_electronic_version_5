# Board reference review

All 1,100 ranks have been reviewed. **1,056 have an order selection and 44 remain board references.** An order selection identifies a catalogue part. The placement record and assembly notes specify any remaining checks before fitting it.

- [Ranks 996–1100](reference_review/996_1100.md) covers the four interfaces matched to named orders, six other reused parts and 13 open interfaces. Check the reversed connector numbering and stencil restrictions before assembly.
- [Ranks 360–986](reference_review/README.md) covers 31 board references and 74 placements, including the proposed SAM-M8Q lands, missing supplier drawings and electrical exclusions.

The original 24 queue entries cover 70 placements. Each part name opens its catalogue definition. All lengths are in millimetres. The dimensions in the source board records take precedence over the display models. Neither table grants assembly approval.

## Named candidates

Six candidate orders cover five ranks and eight sites. The Samtec order already exists at rank 820. Check the locally saved manufacturer drawings linked below before purchase. Rank 380 still needs an electrical solution.

| Rank | Sites | Definition | Decision and remaining checks |
|---:|---:|---|---|
| 380 | 2 | [Huaxin CM4012M00010001](../config/zcode_part_details/electronic_crystal_2520_surface_mount_4_pin_12_mhz_10_pf_100_ohm_esr_huaxin_cm4012m00010001/working.yaml) [PDF](../config/zcode_part_details/electronic_crystal_2520_surface_mount_4_pin_12_mhz_10_pf_100_ohm_esr_huaxin_cm4012m00010001/datsheet.pdf) | **Incompatible as specified.** 12 MHz, 10 pF. The drawing permits 100 Ω ESR against a 50 Ω requirement. Both boards leave case pads 2 and 4 open. Seek a compliant crystal or requalify the oscillator and ground the case. |
| 650 | 3 | [Raltron R26-32.768-12.5-EXT-SMD-TR](../config/zcode_part_details/electronic_crystal_dt_26_surface_mount_2_pin_32_768_khz_12_5_pf_35000_ohm_esr_raltron_r26_32_768_12_5_ext_smd_tr/working.yaml) [PDF](../config/zcode_part_details/electronic_crystal_dt_26_surface_mount_2_pin_32_768_khz_12_5_pf_35000_ohm_esr_raltron_r26_32_768_12_5_ext_smd_tr/datsheet.pdf) | Three sites. Verify EXT suffix, 12.5 pF load, drive and startup. Solder terminals only, 245 °C maximum for 10 seconds. No reflow. |
| 773 | 1 | [4UCON 12313](../config/zcode_part_details/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_40_pin_tall_female_4ucon_12313/working.yaml) [PDF](../config/zcode_part_details/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_40_pin_tall_female_4ucon_12313/datsheet.pdf) | Female underside socket. Ø1.02 mm recommended drill versus Ø1.016 mm board. Check the 13.5 mm installed height and pin 1. |
| 791 | 1 | [ROHM BD49K30G-TL](../config/zcode_part_details/electronic_ic_power_management_voltage_supervisor_3_volt_sot_23_3_rohm_bd49k30g_tl/working.yaml) [PDF](../config/zcode_part_details/electronic_ic_power_management_voltage_supervisor_3_volt_sot_23_3_rohm_bd49k30g_tl/datsheet.pdf) | Three-pin 3 V CMOS detector. Stable mark Dd matches the photo. Reel suffix inferred. Check drive, land overlap and timing. |
| 797 | 1 | [Samtec TSM-120-01-L-DV](../config/zcode_part_details/electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_male_samtec_tsm_120_01_l_dv/working.yaml) [PDF](../config/zcode_part_details/electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_male_samtec_tsm_120_01_l_dv/datsheet.pdf) · [Sullins NPPC202KFMS-RC](../config/zcode_part_details/electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_top_entry_female_without_posts_sullins_nppc202kfms_rc/working.yaml) [PDF](../config/zcode_part_details/electronic_connector_header_2_54_mm_pitch_surface_mount_dual_row_40_pin_top_entry_female_without_posts_sullins_nppc202kfms_rc/datsheet.pdf) | One site contains two components. Top header and bottom socket share 40 nets. Confirm heel coverage, stencil and stack height. |

## Catalogue references

The remaining 19 ranks cover 62 sites. They use 21 new generic definitions and the existing u-blox entry. Pin data and original evidence remain available for every board. Estimated body dimensions, details such as snap engagement, and the provisional display shapes are for visual review only. A shared drawing does not imply interchangeable glass or connectors. Reject any e-paper drawing that requires pin 4 open on these layouts.

| Rank | Sites | Definition | Decision and remaining checks |
|---:|---:|---|---|
| 360 | 3 | [24-way camera](../config/zcode_part_details/electronic_camera_module_24_pin_0_5_mm_pitch_parallel_flex/working.yaml) | Use 0.50 mm pitch. Preserve all three socket layouts. Verify the sensor, lens and flex for each board. |
| 365 | 3 | [2.90 inch e-paper](../config/zcode_part_details/electronic_display_e_paper_2_9_inch_24_pin_0_5_mm_pitch_capacitor_pin_4/working.yaml) | 79 × 36.7 mm outline. Pin 4 is connected. Compare FeatherWing pins 6, 7 and 19 separately. |
| 374 | 2 | [1.54 inch e-paper](../config/zcode_part_details/electronic_display_e_paper_1_54_inch_24_pin_0_5_mm_pitch_capacitor_pin_4/working.yaml) | 31.8 × 37.4 mm outline. Confirm 152 or 200 pixels, colour and controller. Pin 4 is connected. |
| 382 | 2 | [2.13 inch e-paper](../config/zcode_part_details/electronic_display_e_paper_2_13_inch_24_pin_0_5_mm_pitch_capacitor_pin_4/working.yaml) | 59.2 × 29.2 mm outline. Keep Bonnet and EYESPI glass revisions separate. Pin 4 is connected. |
| 388 | 2 | [1.44 inch TFT](../config/zcode_part_details/electronic_display_tft_1_44_inch_14_pin_0_8_mm_pitch_st7735_interface/working.yaml) | 14 contacts at 0.80 mm. Reject the 16-way drawing that grounds the supply contacts. |
| 641 | 5 | [Recessed SMA jack](../config/zcode_part_details/electronic_connector_sma_edge_mount_recessed_surface_mount_jack/working.yaml) | 7.2 mm cut. Socket centre inferred. Confirm RF launch and board thickness. |
| 659 | 11 | [Female fabric snap](../config/zcode_part_details/electronic_connector_snap_7_mm_female_through_hole/working.yaml) | Bottom, Ø2.921 drill. Confirm barrel projection and engagement with #660. |
| 660 | 11 | [Male fabric snap](../config/zcode_part_details/electronic_connector_snap_7_mm_male_surface_mount/working.yaml) | Top, Ø7.62 pad. All 11 nets agree with #659. Check retention with a sample pair. |
| 669 | 3 | [RCA lock jack](../config/zcode_part_details/electronic_connector_rca_through_hole_right_angle_switched_locking/working.yaml) | Three locking terminals. Check BREAK continuity in both plug states. |
| 682 | 2 | [40-way FPC socket](../config/zcode_part_details/electronic_connector_fpc_0_5_mm_pitch_surface_mount_40_pin_right_angle_wide_anchor/working.yaml) | 22.8 mm support spacing. Panel pin = 41 minus board pad. Verify tail face and latch. |
| 713 | 2 | [2.8 inch touch TFT](../config/zcode_part_details/electronic_display_tft_2_8_inch_37_pin_1_mm_pitch_resistive_touch/working.yaml) | 37 contacts on 1 mm pitch. Confirm flex, controller and touch wiring. |
| 734 | 4 | [D2 yellow](../config/zcode_part_details/electronic_led_5_mm_yellow_right_angle_2_54_mm_pitch/working.yaml) · [D3 green](../config/zcode_part_details/electronic_led_5_mm_green_right_angle_2_54_mm_pitch/working.yaml) · [D4 red](../config/zcode_part_details/electronic_led_5_mm_red_right_angle_2_54_mm_pitch/working.yaml) · [D5 blue](../config/zcode_part_details/electronic_led_5_mm_blue_right_angle_2_54_mm_pitch/working.yaml) | Cathode at +1.27 mm. Check post-plating clearance for 0.60 mm holes. A 0.50 mm square lead is too large. |
| 736 | 4 | [2.5 mm stereo jack](../config/zcode_part_details/electronic_connector_audio_2_5_mm_stereo_surface_mount_right_angle_4_mm_locator_spacing/working.yaml) | 4 mm post spacing. Keep pad 4 as input and confirm switch continuity. |
| 744 | 3 | [Simon tilt assembly](../config/zcode_part_details/electronic_sensor_tilt_optical_ball_discrete_through_hole_v5/working.yaml) | Loose ball, keyed tube, emitter and detector. Check polarity and travel on a sample. |
| 761 | 1 | [USB Type A plug](../config/zcode_part_details/electronic_connector_usb_type_a_through_hole_right_angle_male_2_5_mm_setback/working.yaml) | Signal row 2.5 mm behind posts. Confirm shell and tongue clearance. |
| 766 | 1 | [Friction microSD](../config/zcode_part_details/electronic_connector_micro_sd_surface_mount_8_pin_friction_fit_card_detect_6_mm_depth/working.yaml) | 11.25 × 6 mm. Contact 9 is SD_DET. Check switch state and common. |
| 767 | 1 | [60-way socket](../config/zcode_part_details/electronic_connector_header_2_mm_pitch_through_hole_dual_row_60_pin_female_right_angle_4_6_mm_row_spacing/working.yaml) | 2 mm pitch, 4.6 mm between rows. Verify mating height. Brackets are separate. |
| 794 | 1 | [Recessed RP-SMA jack](../config/zcode_part_details/electronic_connector_rp_sma_edge_mount_recessed_surface_mount_jack/working.yaml) | Centre pin visible. 0.8 mm board. Keep separate from #641 and check copper clearance around reliefs. |
| 853 | 1 | [u-blox SAM-M8Q](../parts_source/electronic_sensor_gnss_module_u_blox_sam_m8q/working.yaml) | Reuse existing symbol. Order SAM-M8Q-0. Check ±8.45 mm proposed courtyard and antenna ground. See [CAD review](../kicad_agents/component_records/UBLOX_SAM_M8Q_CAD_EVIDENCE.md). |

## Additional board references

These later entries have one placement each. The board determines the interface. See [research notes](601_1100/research.json) for rejected options and [local evidence](601_1100/research_sources.csv) for sources.

| Rank | Definition | Assembly hold |
|---:|---|---|
| 936 | [1.9 inch 170 × 320 TFT, ST7789 interface](../config/zcode_part_details/electronic_display_tft_1_9_inch_170_x_320_pixel_30_pin_0_5_mm_pitch_st7789_interface/working.yaml) | Hold assembly. Find a panel drawing matching the entire flex, confirm 26–29, LED current and fold. Do not order the socket or breakout as the glass. |
| 948 | [1.69 inch 240 × 280 rounded TFT, ST7789 interface](../config/zcode_part_details/electronic_display_tft_1_69_inch_240_x_280_pixel_12_pin_0_7_mm_pitch_st7789_interface/working.yaml) | Hold assembly. Match the 12 contacts, exposed face, two alignment holes, controller variant and backlight current before selecting the panel. |
| 952 | [myDAQ 20-position 3.81 mm right-angle PCB socket](../config/zcode_part_details/electronic_connector_terminal_block_3_81_mm_pitch_right_angle_20_pin_female_mydaq/working.yaml) | Hold assembly. Confirm mating profile, pin length, electrical pairing of unrouted second row and ratings before use. Keep grounds distinct. |
| 953 | [4 mm surface-mount electret microphone with concentric terminals](../config/zcode_part_details/electronic_sensor_microphone_electret_4_mm_diameter_surface_mount_concentric/working.yaml) | Hold assembly. Find a reflow-qualified concentric part. Check polarity, switched return bias, current, sensitivity and stencil. Do not short the case to ground. |
| 967 | [SD Sniffer integral SD card edge, nine fingers](../config/zcode_part_details/electronic_connector_sd_card_pcb_edge_9_contact_sparkfun_sd_sniffer/working.yaml) | Hold assembly. Exclude U2 from BOM and stencil. Verify thickness, plating, insertion and VSS2 link SJ1 before fabrication. |
| 972 | [SparkFun Himax camera FPC05024-42201 dual-contact socket](../config/zcode_part_details/electronic_connector_fpc_0_5_mm_pitch_24_pin_right_angle_dual_contact_fpc05024_42201/working.yaml) | Hold assembly. Check original dual-contact order, cable thickness, latch and pad overlap. Verify 1.8 V IO interface and conflicts with audio PCLK and D1 trigger. |
| 973 | [USB-C vertical 16-pin receptacle on Adafruit 5993](../config/zcode_part_details/electronic_connector_usb_c_surface_mount_16_pin_vertical_adafruit_5993/working.yaml) | Hold assembly. Identify exact socket, confirm slot plating, pegs, shell and mating height. Verify VBUS limit. 5.1 kΩ Rd resistors are for sink operation. |
| 974 | [2.7 inch tri-colour E-Ink EK79686 interface for Adafruit EYESPI](../config/zcode_part_details/electronic_display_e_ink_2_7_inch_264_x_176_pixel_tri_colour_24_pin_0_5_mm_pitch_ek79686_interface/working.yaml) | Hold assembly. Confirm bare panel order, tail face, pin 4 VGL/NC and high voltage network, waveform and EK79686 driver before substitution. |
| 975 | [4UCON 20217 micro SIM socket interface on Feather 32u4 FONA](../config/zcode_part_details/electronic_connector_micro_sim_surface_mount_6_contact_detect_switch_4ucon_20217_interface/working.yaml) | Hold assembly. Recheck manufacturer drawing, card latch, switch common and pin mapping before ordering. SW and VPP intentionally unused on this board. |
| 983 | [FabFM 16 mm right-angle quadrature encoder interface](../config/zcode_part_details/electronic_switch_rotary_encoder_right_angle_16_mm_fabfm_interface/working.yaml) | Hold assembly. Confirm suffix, counts, contacts, pulse direction, shaft flat, panel key and PCB fit before procurement. |
| 985 | [Nintendo DS touch screen ZIF connector](../config/zcode_part_details/electronic_connector_fpc_0_5_mm_pitch_4_pin_right_angle_zif_nintendo_ds/working.yaml) | Hold assembly. Verify flex side, tail thickness, anchor overlap, order and axis mapping before procurement. |
| 986 | [Adafruit 6354 four-way half-pitch LED current selector](../config/zcode_part_details/electronic_switch_dip_switch_surface_mount_spst_4_position_recessed_actuator_tps61169_interface/working.yaml) | Hold assembly. Require verified rating at least 200 mA on pole 1 including live switching, thermal margin, low contact resistance, body and land check. |

## Recheck

[301–600 mappings](301_600/board_parts.json) · [601–1100 mappings](601_1100/board_parts.json) · [301–600 research](301_600/research.json) · [601–1100 research](601_1100/research.json) · [Display model source](../kicad_agents/ranked_reference_models.py)

Use the relevant batch and rank in the first command for the complete board list, pads, net names and original dimensions. The last command checks display solids in the intake environment without writing meshes or images.

```powershell
python -B -X utf8 -m kicad_agents.ranked_intake --batch 601_1100 734 --pads
python -B -X utf8 -m kicad_agents.review_sam_m8q
python -B -X utf8 -m pytest -q tests/test_ranked_references.py
tmp/intake_render_env/Scripts/python.exe -B -X utf8 -m kicad_agents.ranked_reference_models
```
