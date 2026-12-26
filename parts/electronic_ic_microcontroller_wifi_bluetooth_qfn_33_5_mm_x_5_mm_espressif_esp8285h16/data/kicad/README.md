# KiCad assets: electronic_ic_microcontroller_wifi_bluetooth_qfn_33_5_mm_x_5_mm_espressif_esp8285h16

- [Symbol](electronic_ic_microcontroller_wifi_bluetooth_qfn_33_5_mm_x_5_mm_espressif_esp8285h16.kicad_sym) — `OOMP_Custom:electronic_ic_microcontroller_wifi_bluetooth_qfn_33_5_mm_x_5_mm_espressif_esp8285h16`
- [Machine Solder](machine_solder/electronic_ic_microcontroller_wifi_bluetooth_qfn_33_5_mm_x_5_mm_espressif_esp8285h16.kicad_mod) — `Package_DFN_QFN:QFN-32-1EP_5x5mm_P0.5mm_EP3.7x3.7mm`

## Review

- Official hand_solder footprint unavailable: not selected

ESP8285H16 2 MB Wi-Fi only, NRND. Bluetooth in the legacy ID is incorrect. No purchase confirmed. Verify H16 before use. Leave VDD_RTC 5 open. Ground EP33. Provide 12k to ground on 31. Reserve flash 20-23. Check straps 13-15, never pull TXD low during power-up. Verify RF matching, return paths, oscillator, thermal vias, mask, paste and stencil process at board level.

Silkscreen code: `6WQNQ`. Source provenance: [manifest](manifest.yaml).

Derived from the [official KiCad libraries](https://www.kicad.org/libraries/license/).
