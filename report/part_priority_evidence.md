# Priority parts follow-up

**122 parts reviewed across 78 projects and 172 usage records.** None of these IDs are in the queue. The 121 parts waiting on PDFs account for 163 records in 72 projects. The [nine fuse positions](part_fuse_1206.md) add six distinct projects. These counts measure matches in project files. They do not establish which parts were purchased.

[Placement checks](part_priority_placements.csv) · [Fuse checks](part_fuse_1206.md) · [Priorities](part_priorities.md)

## Documents still needed

| Order | Source | Parts | Projects | Records | Evidence to check |
| ---: | --- | ---: | ---: | ---: | --- |
| 1 | [FOJAN FJ-JS-3001 V2.0](https://datasheet.lcsc.com/lcsc/2111020930_FOJAN-FRC0603F3603TS_C2907029.pdf) | 119 | 42 | 94 | Check the revision, case tables and F/J code definitions. The host listing is for a single 0603 value. |
| 2 | [Samsung CL05A475KP5NRNC](https://product.samsungsem.com/mlcc/CL05A475KP5NRN.do) | 1 | 23 | 55 | Confirm 0402, 4.7 µF, X5R, 10 V and ±10% on the same specification. Check the final C packaging code separately if omitted. |
| 3 | [ST LIS3DH](https://www.st.com/resource/en/datasheet/lis3dh.pdf) · [alternate from JEDP U1](https://www.st.com/resource/en/datasheet/cd00274221.pdf) | 1 | 13 | 14 | Locate LIS3DHTR in the ordering table and confirm LGA-16 tape and reel. |

The local PDF index covers 1,098 unique documents. Git history added four more distinct files to check. No qualifying sheet was located. The Samsung family catalogue omits the exact combination. The three document groups still score 91, 91 and 92 respectively. The generic fuse stays at 61. No candidate was made a preferred purchase.

## FOJAN case checks

The existing catalogue and LCSC records agree on value, tolerance and power for all 119 codes. Use these figures to check the series PDF when available. F means ±1% and J means ±5%.

| Case | Used parts | F | J | Listed power |
| --- | ---: | ---: | ---: | ---: |
| 0402 | 10 | 27 | 1 | 62.5 mW |
| 0603 | 7 | 22 | 1 | 100 mW |
| 0805 | 4 | 17 | 2 | 125 mW |
| 1206 | 1 | 25 | 20 | 250 mW |
| 0201 | 0 | 2 | 2 | 50 mW |

OpenLog Artemis R29 explicitly says 220 kΩ, 0402, 1/16 W and 1%. Those requirements agree with the catalogue. EasyDuino ESP32S3 R9 names C25882 while the FOJAN catalogue choice is C2929911. Check equivalence before changing the BOM.

## Assembly exceptions

- **Adafruit LIS331 U1** has LIS3DHTR in both EAGLE files. The board text includes LIS331HH. Hold this match for confirmation against the assembly BOM. Only three other records explicitly give LIS3DHTR. Ten give the base device only.
- **JEDP LIS3DH breakout** contributes separate PCB and schematic records under different references. Check the two references together before calculating purchase quantities.
- **OSHCamp23 C25 and C27** specify JLC assembly code C23733. The Samsung catalogue entry is C368809. Both schematic values are 4u7. Verify the electrical specification and DC bias behaviour before substituting.
- **Bus Pirate 5 rev10a and current** use [a separate supplier listing for C402](https://item.szlcsc.com/108589.html) from [C201, C202, C401, C404 and C407](https://item.szlcsc.com/1877.html). The 4.7 µF labels alone cannot establish interchangeability.

## Checking incoming PDFs

Run `python action_check_priority_documents.py path/to/document.pdf` with one or more paths. The checker uses PyMuPDF to list matching PDF pages and SHA-256 digests. Review each row visually because different variants can appear together and scans may have no text layer. Archive only verified documents. For FOJAN, use one shared source with a reviewed page per covered variant.
