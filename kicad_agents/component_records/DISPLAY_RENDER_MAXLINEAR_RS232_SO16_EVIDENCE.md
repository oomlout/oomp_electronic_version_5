# MaxLinear RS-232 SO-16 display evidence

Manufacturer datasheets confirm each exact orderable and NSOIC-16 package. Their narrow SOIC drawings specify 3.90 mm nominal body width, 6.00 mm nominal overall width, 1.27 mm pitch and 1.75 mm maximum overall height. The catalogue lists 9.9 × 3.9 mm without height or footprint; the KiCad SOIC-16 model is illustrative and not a verified PCB footprint.

Neither datasheet reviewed establishes the exact top marking for these orderables. The family identifiers below are illustrative; logo, grade, date and lot codes are omitted, and typography and placement are illustrative.

| Part ID | Orderable | Illustrative text | Manufacturer source |
| --- | --- | --- | --- |
| `electronic_ic_interface_rs_232_transceiver_soic_16_maxlinear_sp232een_l_tr` | SP232EEN-L/TR | `SP232E` | [MaxLinear datasheet](https://www.maxlinear.com/ds/sp202e_sp232e_sp233e.pdf?productId=414) |
| `electronic_ic_interface_rs_232_transceiver_soic_16_maxlinear_sp3232eben_l_tr` | SP3232EBEN-L/TR | `SP3232EB` | [MaxLinear datasheet](https://www.maxlinear.com/ds/sp3222eb_sp3232eb.pdf) |

## SP232EEN-L/TR symbol-only CAD review

The Exar SP202E/SP232E sheet, locally captured as `tmp/terra_cad/sheets/j383.pdf`, lists the exact orderable on PDF page 16 and shows the SP232E pin assignment on page 5. `Interface_UART:MAX232` matches all 16 numbered pins: 1 C1+, 2 V+, 3 C1−, 4 C2+, 5 C2−, 6 V−, 7 T2OUT, 8 R2IN, 9 R2OUT, 10 T2IN, 11 T1IN, 12 R1OUT, 13 R1IN, 14 T1OUT, 15 GND and 16 VCC. KiCad's VS+ and VS− names denote the datasheet's V+ and V− charge-pump outputs. Capacitor terminals are passive, charge-pump outputs are power outputs, transmitter/receiver inputs and outputs have corresponding electrical types, and supplies are power inputs.

The package drawing on PDF page 15 identifies JEDEC MS-012 variation AC, but its D, E1 and E dimensions are basic values without limits. Obtain the applicable standard or manufacturer tolerances before verifying a footprint and its courtyard. The approved symbol is a partial CAD set; no footprint is approved and fallback remains disabled.
