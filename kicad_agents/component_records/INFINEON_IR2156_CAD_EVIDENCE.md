# Infineon IR2156STRPBF symbol review

The [Infineon product page](https://www.infineon.com/part/IR2156S) identifies IR2156STRPBF as 14-lead SOIC. The [IR2156(S)PbF data sheet](https://www.infineon.com/assets/row/public/documents/24/49/ir2156.pdf), cached at `tmp/terra_cad/sheets/j49.pdf`, p. 6 defines 1 NC, 2 VCC, 3 VDC, 4 RT, 5 RPH, 6 CT, 7 CPH, 8 COM, 9 SD, 10 CS, 11 LO, 12 VS, 13 HO and 14 VB. Page 1 identifies the S package as SOICN14.

A guarded rectangular 74HC595 master is replaced with the complete IR2156-specific pinout; it does not imply 74HC595 function or ratings. LO and HO are outputs, VDC/SD/CS are inputs, timing pins and the floating VS return are passive, COM/VCC/VB are supply pins and pin 1 is no-connect. The device has a VCC clamp: follow the manufacturer's supply, bootstrap, high-voltage and isolation requirements.

The previously approved machine and hand footprints are retained byte-for-byte and are independently approved only; the symbol is not associated with either footprint. Confirm actual package lead placement, land compatibility and maximum body/protrusion courtyard against manufacturer evidence before combined approval. Default official silk is accepted, and fallback is disabled. Page 20 body dimensions were recorded in `DISPLAY_RENDER_INFINEON_IR2156_SO14_EVIDENCE.md`; these alone do not establish complete assembly fit.

## Mechanical follow-up

The scanned manufacturer drawing on p. 20 identifies the narrow SOIC as MS-012AB: body length 8.56–8.74 mm, body width 3.81–3.99 mm, span 5.80–6.20 mm, 1.27 mm pitch, solderable lead length 0.41–1.27 mm and lead width 0.36–0.46 mm. Note 6 excludes mould protrusions up to 0.15 mm; the lead-position frame specifies diameter 0.25 mm at maximum material condition. No recommended PCB land is shown on that page.

The retained KiCad footprint has 1.95 × 0.60 mm pads on 1.27 mm pitch at x ±2.475 mm; the copper outer edge is x ±3.45 mm, or 0.35 mm beyond the maximum 6.20 mm span. Its 0.60 mm width is narrower than the conservative 0.46 + 0.25 = 0.71 mm envelope obtained when maximum lead width and the full MMC position diameter are combined; this flags a fit-analysis question, not a demonstrated assembly failure, because datum alignment, tolerances and acceptable solder fillets require proper evaluation. Obtain a manufacturer-recommended land for this exact 14-pin package or a documented compatible assembly assessment.

The retained courtyard reaches y ±4.58 mm over the central body, compared with 8.74/2 + 0.15 = 4.52 mm maximum end extent, leaving only 0.06 mm. It reaches x ±2.20 mm at the ends, compared with 3.99/2 + 0.15 = 2.145 mm conservative side extent, leaving 0.055 mm. Both are below the 0.25 mm placement margin used in the reviewed package corrections. Revise the courtyard after combined-use review; preserve the approved partial footprint assets until then.
