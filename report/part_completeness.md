# Part completeness

**91.6/100 average** across 3,209 parts. Median 100. Full selection.

**1,880** complete | **367** with gaps | **962** for review | **0** invalid

Completeness measures recorded details and files. Verify engineering and purchasing decisions separately.

- **112** lack only a README datasheet link. Check the existing PDF before publishing.
- **727** lack both a recognised local PDF and a public datasheet link on the part page.
- KiCad manifests report **2,928** complete, **147** partially approved, **0** needing review and **134** exempt.

## Most common gaps

| Check | Missing / applicable | Largest affected family |
| --- | ---: | --- |
| Check or add the local or shared datasheet PDF | 902 / 3,015 | resistor (328) |
| Link a local or online datasheet from the README | 902 / 3,015 | ic (283) |
| Cite a drawing, datasheet or pages | 625 / 3,015 | ic (276) |
| Check numbered pins, names and types | 424 / 1,749 | ic (222) |
| Add a supported supplier listing or product URL | 358 / 3,015 | connector (204) |
| Add structured family specifications | 203 / 3,048 | resistor (55) |
| Resolve the KiCad manifest review | 147 / 3,075 | connector (46) |
| Check the machine footprint and manifest hash | 130 / 3,075 | connector (46) |
| Check the maker and printed order code | 72 / 1,395 | ic (42) |
| Supply a dimensioned SVG or assembly drawing | 14 / 3,209 | resistor (5) |
| Check the symbol file and manifest hash | 13 / 3,075 | diode (8) |
| Record positive length and width in mm | 11 / 3,209 | connector (7) |
| Publish a README containing the part ID | 2 / 3,209 | led (1) |
| Regenerate web.yaml with the correct ID | 2 / 3,209 | led (1) |
| Regenerate a drawer label SVG | 2 / 3,159 | led (1) |

## Families

| Family | Parts | Mean / 100 | Complete | Review or invalid | Most frequent gap |
| --- | ---: | ---: | ---: | ---: | --- |
| resistor | 729 | 90.9 | 396 | 209 | pdf (328) |
| ic | 603 | 85.4 | 275 | 316 | pdf (305) |
| connector | 556 | 92.4 | 279 | 180 | supplier (204) |
| capacitor | 549 | 97.0 | 382 | 53 | link (165) |
| transistor | 192 | 97.5 | 175 | 12 | reference (11) |
| led | 171 | 98.3 | 158 | 9 | link (8) |
| diode | 147 | 91.2 | 64 | 81 | pins (71) |
| mounting_hole | 50 | 100.0 | 50 | 0 | - |
| crystal | 41 | 94.6 | 35 | 6 | pdf (6) |
| resistor_array | 38 | 91.4 | 30 | 8 | spec (8) |
| fuse | 26 | 84.8 | 13 | 11 | pdf (11) |
| switch | 20 | 75.7 | 7 | 12 | spec (11) |
| inductor | 16 | 87.5 | 10 | 5 | pdf (5) |
| sensor | 16 | 65.1 | 0 | 14 | supplier (15) |
| ferrite_bead | 9 | 83.1 | 4 | 5 | pdf (5) |
| heatsink | 9 | 68.0 | 0 | 9 | pdf (9) |
| relay | 8 | 86.4 | 2 | 6 | pins (6) |
| buzzer | 5 | 74.0 | 0 | 3 | pdf (3) |
| prototyping | 5 | 57.0 | 0 | 5 | pdf (5) |
| wire | 3 | 57.0 | 0 | 3 | pdf (3) |
| display | 2 | 59.5 | 0 | 2 | reference (2) |
| ntc_thermistor | 2 | 65.0 | 0 | 2 | pdf (2) |
| photointerrupter | 2 | 55.5 | 0 | 2 | pins (2) |
| phototransistor | 2 | 72.0 | 0 | 2 | pins (2) |
| potentiometer | 2 | 73.0 | 0 | 2 | spec (2) |
| antenna | 1 | 63.0 | 0 | 1 | spec (1) |
| battery | 1 | 40.0 | 0 | 1 | dimensions (1) |
| ir_receiver | 1 | 87.0 | 0 | 1 | pdf (1) |
| module | 1 | 97.0 | 0 | 0 | drawing (1) |
| photodiode | 1 | 72.0 | 0 | 1 | pins (1) |
| transformer | 1 | 58.0 | 0 | 1 | spec (1) |

## Ten lowest scores

| Score | Status | Part ID | Gaps |
| ---: | --- | --- | --- |
| 33 | Review | `electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb` | dimensions, spec, pins, pdf, link, reference, mpn, supplier, footprint, manifest |
| 35 | Review | `electronic_connector_usb_c_surface_mount_12_pin_usb_c_12_pin_generic` | dimensions, spec, pins, pdf, link, reference, supplier, footprint, manifest |
| 40 | Review | `electronic_battery_coin_cell_6_8_mm_maxell_ml414h` | dimensions, spec, pins, pdf, link, mpn, supplier, footprint, manifest |
| 41 | Review | `electronic_ic_sensor_hall_effect_sot_23_5_silicon_labs_si7211_b_00_iv` | spec, pins, pdf, link, reference, mpn, supplier, footprint, manifest |
| 41 | Review | `electronic_ic_sensor_hall_effect_sot_23_silicon_labs_si7201_b_06_iv` | spec, pins, pdf, link, reference, mpn, supplier, footprint, manifest |
| 41 | Review | `electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01` | spec, pins, pdf, link, reference, mpn, supplier, footprint, manifest |
| 41 | Review | `electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s` | spec, pins, pdf, link, reference, mpn, supplier, footprint, manifest |
| 43 | Review | `electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs` | spec, pins, pdf, link, reference, supplier, footprint, manifest |
| 43 | Review | `electronic_connector_coin_cell_holder_through_hole_cr1220` | spec, pins, pdf, link, reference, supplier, footprint, manifest |
| 43 | Review | `electronic_connector_sma_edge_mount` | spec, pins, pdf, link, reference, supplier, footprint, manifest |
