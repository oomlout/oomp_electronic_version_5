# Part completeness

**95.0/100 average** across 10 parts. Median 95. Random sample with seed 42.

**4** complete | **4** with gaps | **2** for review | **0** invalid

Completeness measures recorded details and files. Verify engineering and purchasing decisions separately.

- **2** lack only a README datasheet link. Check the existing PDF before publishing.
- **2** lack both a recognised local PDF and a public datasheet link on the part page.
- KiCad manifests report **9** complete, **0** partially approved, **0** needing review and **1** exempt.

## Most common gaps

| Check | Missing / applicable | Largest affected family |
| --- | ---: | --- |
| Link a local or online datasheet from the README | 4 / 10 | capacitor (2) |
| Check or add the local or shared datasheet PDF | 2 / 10 | capacitor (1) |
| Add a supported supplier listing or product URL | 2 / 10 | connector (1) |

## Families

| Family | Parts | Mean / 100 | Complete | Review or invalid | Most frequent gap |
| --- | ---: | ---: | ---: | ---: | --- |
| capacitor | 3 | 93.0 | 1 | 1 | link (2) |
| connector | 3 | 94.0 | 1 | 1 | pdf (1) |
| transistor | 2 | 97.5 | 1 | 0 | supplier (1) |
| resistor | 1 | 94.0 | 0 | 0 | link (1) |
| crystal | 1 | 100.0 | 1 | 0 | - |

## Parts

| Score | Status | Part ID | Gaps |
| ---: | --- | --- | --- |
| 85 | Review | `electronic_capacitor_0603_150_nano_farad` | pdf, link |
| 87 | Review | `electronic_connector_terminal_block_3_5_mm_pitch_through_hole_10_pin_green_4ucon_technology_19704` | pdf, link |
| 94 | Gaps | `electronic_capacitor_1206_390_pico_farad` | link |
| 94 | Gaps | `electronic_resistor_0805_43_ohm` | link |
| 95 | Gaps | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_14_pin_jst_sm14b_srss_tb` | supplier |
| 95 | Gaps | `electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7` | supplier |
| 100 | Complete | `electronic_capacitor_1210_10_micro_farad` | - |
| 100 | Complete | `electronic_connector_header_2_54_mm_pitch_housing_4_pin_black_harwin_m20_1060400` | - |
| 100 | Complete | `electronic_crystal_hc_49s_smd_surface_mount_2_pin_22_1184_mhz_20_pf_45_ohm_esr` | - |
| 100 | Complete | `electronic_transistor_to_220ab_mosfet_n_channel_enhancement_mode_100_volt_75_amp_infineon_technologies_irfb4710pbf` | - |
