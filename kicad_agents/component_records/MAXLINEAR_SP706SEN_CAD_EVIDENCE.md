# MaxLinear SP706SEN-L/TR symbol-only CAD review

The prior [MaxLinear product review](DISPLAY_RENDER_MAXLINEAR_SP706S_SOIC8_EVIDENCE.md)
confirms exact SP706SEN-L/TR as NSOIC-8. The manufacturer-authored
[Exar datasheet](https://atta.szlcsc.com/upload/public/pdf/source/20151007/1457707425946.pdf),
cached as `tmp/terra_cad/sheets/j139.pdf`, lists that exact orderable on
page 6. Pages 4–5 give the SOIC pinout: 1 active-low MR, 2 VCC, 3 GND,
4 PFI, 5 active-low PFO, 6 WDI, 7 active-low RESET and 8 active-low WDO.
The MSOP has a different numbering and is not covered by this approval.
KiCad DIO705 has these functions and numbers; the guarded derivation changes
MR from passive to input because Exar specifies it as an input with pull-up.
The datasheet specifies reset and watchdog outputs independently: watchdog
timeout does not assert reset unless WDO is connected to MR.

Only the symbol is approved. The manufacturer drawing on page 15 gives
SOIC body length 4.90, body width 3.90, lead span 6.00 and pitch 1.27 mm
as basic dimensions without a tolerance or complete geometric tolerance
scheme. Obtain the applicable JEDEC MS-012 variation AA tolerances or an
equivalent manufacturer drawing with limits, then check the lands and
courtyard. No footprint has been approved; fallback remains disabled.
