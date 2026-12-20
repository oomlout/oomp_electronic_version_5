# Research notes: SK6805-EC15 (OPSCO Optoelectronics) — 14 Dec 2026

## Evidence sources
- LCSC C2890035 product page: https://www.lcsc.com/product-detail/C2890035.html
- JLCPCB C2890035: https://jlcpcb.com/partdetail/OPSCO-SK6805-EC15/C2890035
- Datasheet PDF (13 pages): SK6805-EC15-001, Rev A/1. Downloaded SHA-256: 7862e1b38734e98826262766ff7b654292008c626bc265c91798eabcd447df0f

## Verified facts
- Manufacturer: OPSCO (Guangdong OPSO Technology Co., Ltd / 广东欧思科科技股份有限公司)
- MPN: SK6805-EC15
- Package: SMD-4P, 1.5x1.5mm body, height 0.65mm, ±0.1mm tolerance (p.4)
- Pinout (p.4): 1=DIN (data input), 2=VDD (power supply), 3=DOUT (data output), 4=GND (ground)
- Working voltage VDD: 3.7–5.5 V, typical 5.0 V (p.5 table, p.6 IC electrical)
- Output drive current per color channel: typ 5 mA, range 4.7–6.3 mA at VDS=1V
- Data rate: 800 Kbps max (p.3, p.7)
- Operating temp: -40 to +80 °C; Storage: -40 to +80 °C (p.5)
- ESD: 2 kV human mode (p.5)
- Viewing angle: 160°; lens semi-transparent/translucent (p.3, LCSC spec)
- Recommended pad size: 0.55 x 0.40 mm per corner pad (p.5)
- Bottom view shows V-notch mark between upper two pads as orientation indicator
- Top view: IC block on left, three LED dies B/R/G arranged right side
- 256-level grayscale, single-line zero code protocol, infinite cascade
- PWM frequency 1 kHz; 24-bit data structure

## Package marking
- At 1.5 x 1.5 mm scale this part has no printed alphanumeric marking code on the lens face.
- The bottom view shows a V-notch between pads as orientation mark (not an alphanumeric marking).
- Top face shows only the translucent LED lens with IC and RGB die blocks underneath — no visible text.

## KiCad verification
- Symbol LED:SK6805 exists in KiCad 10.99 but has pin mapping 1=DOUT, 2=VSS, 3=DIN, 4=VDD which does NOT match this datasheet (1=DIN, 2=VDD, 3=DOUT, 4=GND).
- Footprint LED_SMD:LED_SK6805_PLCC4_2.4x2.7mm_P1.3mm exists but is for a larger variant (2.4 x 2.7 mm), not this 1515 package.
- No suitable 1515 footprint found in installed KiCad libraries.
- kicad fields omitted — symbol pinout mismatch and no matching 1515 footprint.

## Uncertainties
- Whether all queued boards with SK6805_1515 label use this exact OPSCO EC15 variant or a compatible replacement (datasheet not compared against board footprints).
- Quiescent current value not found in extractable text.
