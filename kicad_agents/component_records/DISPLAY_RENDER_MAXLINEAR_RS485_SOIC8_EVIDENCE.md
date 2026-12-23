# MaxLinear RS-485 SOIC-8 display evidence

MaxLinear lists the exact SP485EEN-L/TR and SP3485EN-L/TR orderables in NSOIC8 on the product pages linked below. The [SP3485 datasheet](https://www.maxlinear.com/Document/index?id=22069&languageid=1033&partnumber=SP3485&type=Data+Sheets) confirms the package and the industrial temperature grade. The catalogue specifies 4.9 × 3.9 mm body dimensions and the SOIC-8 footprint for both; SP485E also has 1.75 mm height, while SP3485 has no recorded height. The generic KiCad SOIC-8 model is illustrative, not a manufacturer-qualified mechanical model.

Manufacturer sources reviewed do not establish exact top markings for these orderables. The displayed family identifiers are illustrative; suffixes, logo, lot/date codes, typeface and placement are omitted or illustrative.

| Part ID | Orderable | Illustrative text | Manufacturer source |
| --- | --- | --- | --- |
| `electronic_ic_interface_rs_485_transceiver_soic_8_maxlinear_sp485een_l_tr` | SP485EEN-L/TR | `SP485E` | [MaxLinear product page](https://www.maxlinear.com/SP485EEN-L) |
| `electronic_ic_interface_rs_485_transceiver_soic_8_maxlinear_sp3485en_l_tr` | SP3485EN-L/TR | `SP3485` | [MaxLinear product page](https://www.maxlinear.com/product/interface/serial-transceivers/rs-485-rs-422/sp3485) |

## SP3485EN-L/TR symbol-only CAD review

The Exar SP3485 sheet, locally captured as `tmp/terra_cad/sheets/j69.pdf`, lists the exact orderable on page 9. Its pin diagram and page 7 truth tables confirm `Interface_UART:SP3485EN`: 1 RO, 2 active-low RE, 3 DE, 4 DI, 5 GND, 6 A, 7 B and 8 VCC. The bus pins are bidirectional and the other electrical types match their functions; the truth table confirms A/B polarity.

The page 8 drawing identifies JEDEC MS-012 variation AA, but its D, E1 and E dimensions are basic values without limits. Obtain the applicable standard or manufacturer tolerances before verifying the footprint and its courtyard. The approved symbol is a partial CAD set; no footprint is approved and fallback remains disabled.
