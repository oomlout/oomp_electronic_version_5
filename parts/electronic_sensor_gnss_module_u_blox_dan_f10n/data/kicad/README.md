# KiCad assets: electronic_sensor_gnss_module_u_blox_dan_f10n

- [Symbol](electronic_sensor_gnss_module_u_blox_dan_f10n.kicad_sym) — `OOMP_Custom:electronic_sensor_gnss_module_u_blox_dan_f10n`
- [Machine Solder](machine_solder/electronic_sensor_gnss_module_u_blox_dan_f10n.kicad_mod) — `OOMP_Custom:electronic_sensor_gnss_module_u_blox_dan_f10n`

## Review

- Official hand_solder footprint unavailable: not selected

Use only for DAN-F10N-01B-00. Confirm order. RXD 9 and TXD 10 per integration manual Table 1 and data sheet Table 9. Disregard conflicting pin-state numbering in Table 10. SAFEBOOT_N 18 and TIMEPULSE 20 are linked through 1 kohm. Leave reserved open. Connect EP and all GND pads to a via-stitched solid ground plane, no signal traces beneath. Centre on 70 x 70 mm ground, keep components 10 mm away and review signal transitions per manual p71. Courtyard 21 x 21 mm only. Allow for panel tabs, height up to 12.4 mm, RF routing and stencil process (130 um recommended).

Silkscreen code: `5M4M0W`. Source provenance: [manifest](manifest.yaml).

Derived from the [official KiCad libraries](https://www.kicad.org/libraries/license/).
