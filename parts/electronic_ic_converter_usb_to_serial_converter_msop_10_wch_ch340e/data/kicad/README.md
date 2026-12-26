# KiCad assets: electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e

- [Symbol](electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e.kicad_sym) — `OOMP_Custom:electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e`
- [Machine Solder](machine_solder/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e.kicad_mod) — `Package_SO:MSOP-10_3x3mm_P0.5mm`

## Review

- Official hand_solder footprint unavailable: not selected

CH340E only. WCH CH340DS1 v3.4 pp1-3 E diagram confirms V3 pin 10, resolving the older translation. V3 passive in ERC. At 3.3 V tie V3 to VCC. At 5 V bypass V3 to ground with 0.1 uF only. Always bypass VCC with 0.1 uF. Pin 6 TNOW. WCH package guide 2E p25 nominal MSOP10 3 x 3, width across leads 4.9, pitch 0.50. Stock KiCad 1.50 x 0.35 lands, row centres 4.20, 0.40 nominal toe and 0.15 interpad gap. Confirm actual purchase, tolerances, mask web and clearance before manufacture.

Silkscreen code: `36G25`. Source provenance: [manifest](manifest.yaml).

Derived from the [official KiCad libraries](https://www.kicad.org/libraries/license/).
