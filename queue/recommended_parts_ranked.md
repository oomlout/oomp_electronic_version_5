# Recommended OOMP catalogue additions

The [4 December 2026 matching audit](catalog_additions.csv) identified **124 catalogue candidates covering 654 unmatched component references**. A reference is one component position on a board. The counts show potential matching coverage in that audit.

The first 12 entries follow the earlier recommendation. The two exact ordering codes and the eight resistor arrays come first because their source evidence is stronger. The two LED candidates follow because of their potential coverage and the variant checks they still need. After rank 12, more affected projects rank higher, with reference count breaking ties. Array values keep their audit order within the batch.

## Original shortlist

### 1. MCP73831T-2ACI/OT — single-cell battery charger

**49 references across 49 projects.** Microchip's exact ordering code specifies a 4.20 V charge-regulation variant in a five-lead SOT-23 package, supplied on tape and reel. Check pins 1–5 against the board symbol before adding the record.

Search for `MCP73831T-2ACI/OT SOT-23-5` or `C424093`. JLCPCB lists that code against the exact Microchip MPN. [Microchip datasheet](https://www.microchip.com/content/dam/mchp/documents/APID/ProductDocuments/DataSheets/MCP73831-Family-Data-Sheet-DS20001984H.pdf) · [JLCPCB part listing](https://jlcpcb.com/partdetail/MicrochipTech-MCP73831T_2ACIOT/C424093)

### 2. DMG2305UX-7 — P-channel MOSFET

**37 references across 24 projects.** The full code appears in the Eagle symbol. Diodes Incorporated lists it in SOT-23. Compare gate, source and drain against the board pad numbers, and retain the `-7` ordering suffix when searching.

Search for `DMG2305UX-7 Diodes Incorporated SOT-23`. If you start from a SparkFun schematic, also try `TRAN-14388` or `TRANS-14388` as source identifiers. [Diodes Incorporated datasheet](https://www.diodes.com/datasheet/download/DMG2305UX.pdf)

### 3–10. 4 × 0603 convex resistor arrays

**47 references combined.** The audit verified four isolated resistor pairs on each eight-pad `RESPACK_4X0603` layout. Some listings describe the overall body as 1206 / 3216 metric. Compare the drawing for pad pitch, body outline and convex terminations, and check resistance, tolerance and power per element. The Bourns CAT/CAY drawing is a starting point for comparing termination styles and pin maps. [Bourns array datasheet](https://www.bourns.com/docs/Product-Datasheets/CATCAY.pdf)

| Rank | Value per element | References | Projects | Search terms |
|---:|---|---:|---:|---|
| 3 | 33 Ω | 14 | 2 | `33 ohm 4 isolated convex 8 pin 4x0603 resistor array` |
| 4 | 220 Ω | 12 | 5 | `220 ohm 4 isolated convex 8 pin 4x0603 resistor array` |
| 5 | 22 Ω | 6 | 1 | `22 ohm 4 isolated convex 8 pin 4x0603 resistor array` |
| 6 | 5.1 kΩ | 4 | 4 | `5.1 kohm 4 isolated convex 8 pin 4x0603 resistor array` |
| 7 | 47 kΩ | 3 | 3 | `47 kohm 4 isolated convex 8 pin 4x0603 resistor array` |
| 8 | 20 kΩ | 3 | 2 | `20 kohm 4 isolated convex 8 pin 4x0603 resistor array` |
| 9 | 2.2 kΩ | 3 | 1 | `2.2 kohm 4 isolated convex 8 pin 4x0603 resistor array` |
| 10 | 100 Ω | 2 | 2 | `100 ohm 4 isolated convex 8 pin 4x0603 resistor array` |

### 11. WS2812B3535 — four-pad addressable RGB LED candidate

**83 references across 17 projects.** On the Adafruit Feather RP2040, the source records `C5183448` for LED1. That code resolves to OPSCO `SK6812MINI-B-012`. Its datasheet pin order agrees with the saved schematic for LED1 (1 DIN, 2 VDD, 3 DOUT, 4 GND). Compare the land pattern, emitting face and mounting orientation for that board, then check other boards individually before mapping the shared `WS2812B3535` label. Review `FULLPADS` footprints on their own evidence. [LCSC C5183448 listing](https://www.lcsc.com/product-detail/C5183448.html) · [OPSCO datasheet](https://www.tme.eu/Document/0b1bb699267cf897c9ba890bb0714567/SK6812MINI-B-012.pdf#page=4)

Search for `C5183448 SK6812MINI-B-012 datasheet` for the Feather. For boards where `WS2812B3535` is the only clue, look up `Worldsemi WS2812B-Mini-V6 3535 datasheet` and compare its pin order and drawing to the original design. [Worldsemi 3535 datasheet](https://www.world-semi.com/downloads/datasheets/en/ws2812b-mini-v6-1.0.pdf)

### 12. APA102-2020 — six-pad clocked RGB LED candidate

**60 references on one project**, SparkFun's 3-inch LuMini ring. The source identifies six pads for clock in/out, data in/out, power and ground. Use the SparkFun board as the footprint reference and confirm the exact orderable LED and its six-pad orientation.

Search for `APA102-2020 2x2 mm 6 pad datasheet` or `DIO-13883 APA102 LuMini`. The SparkFun page documents the installed LED on the ring. Adafruit provides the discrete-part datasheet. [SparkFun LuMini guide](https://learn.sparkfun.com/tutorials/lumini-ring-hookup-guide/introduction) · [Adafruit APA102-2020 datasheet link](https://learn.adafruit.com/adafruit-dotstar-leds/individual-dotstars)

## Remaining candidates

Paste the search terms into LCSC or the JLCPCB parts library for assembly codes, or into DigiKey, Mouser, Farnell or RS for distributor listings. A SparkFun source code can help track down the original BOM or schematic. For passives, use the original board's ratings where stated. Check resistor tolerance and power, especially for low-ohm current-sense parts. For capacitors, compare dielectric, voltage rating and tolerance, and check effective capacitance under DC bias where relevant.

| Rank | Component | Package or source footprint | References | Projects | Search terms and checks |
|---:|---|---|---:|---:|---|
| 13 | PRTR5V0U2F | SOT886, six pads | 19 | 18 | `Nexperia PRTR5V0U2F SOT886 datasheet`. Dual-line ESD protection. Check the six-pad SOT886 pin map against the PCB. [Nexperia](https://www.nexperia.com/product/PRTR5V0U2F) · Source `DIO-14084` |
| 14 | SK6805_1515 | 1515, four pads | 17 | 17 | `OPSCO SK6805-EC15 C2890035 1515 datasheet`. LCSC identifies `C2890035` as OPSCO `SK6805-EC15`. Check pin 1 and the pad layout against boards with the mixed WS2812B/SK6805 label. [LCSC part drawing](https://www.lcsc.com/product-image/C2890035.html) |
| 15 | 240 Ω | 0603 | 18 | 12 | `0603 240 ohm SMD resistor` · Source `RES-07849` |
| 16 | 10 µF | 1210 | 13 | 11 | `1210 10 uF SMD capacitor` · Source `CAP-09824` |
| 17 | NCP1117ST50T3G | SOT-223 | 8 | 8 | `onsemi NCP1117ST50T3G 5V SOT-223 datasheet`. Fixed 5 V regulator. Check the tab connection and the four footprint pads. |
| 18 | 100 µF | 1210 | 10 | 6 | `1210 100 uF 6.3 V SMD capacitor`. 6.3 V is stated for some occurrences. Check each source. |
| 19 | FT232RL | SSOP-28 | 6 | 6 | `FTDI FT232RL SSOP-28 datasheet`. USB-to-UART bridge. Check the 28-pin SSOP assignment and the packaging suffix. [FTDI](https://ftdichip.com/products/ft232rl/) · Source `IC-00870` |
| 20 | 0.47 Ω | 0805 | 6 | 6 | `0805 0.47 ohm current sense SMD resistor` |
| 21 | 49.9 kΩ | 0805 | 10 | 5 | `0805 49.9 kohm 1% SMD resistor` |
| 22 | 47 nF | 0402 | 9 | 4 | `0402 47 nF SMD capacitor` · Source `CAP-14243` |
| 23 | 1.87 MΩ | 0805 | 8 | 4 | `0805 1.87 Mohm SMD resistor` |
| 24 | 340 kΩ | 0805 | 6 | 4 | `0805 340 kohm SMD resistor` |
| 25 | 240 Ω | 0402 | 5 | 4 | `0402 240 ohm SMD resistor` |
| 26 | 5.62 kΩ | 0603 | 4 | 4 | `0603 5.62 kohm SMD resistor` · Source `RES-09823` |
| 27 | 715 Ω | 0603 | 4 | 4 | `0603 715 ohm SMD resistor` · Source `RES-07850` |
| 28 | B3F-1000 | B3F-10XX, four through-hole pads | 15 | 3 | `Omron B3F-1000 6 mm through-hole tactile switch datasheet`. Check actuator height, operating force and the two contact pairs. [Omron B3F datasheet](https://components.omron.com/us-en/datasheet_pdf/A070-E1.pdf) |
| 29 | 49.9 Ω · 0.5 W | 1206 | 11 | 3 | `1206 49.9 ohm 0.5 W 1% SMD resistor` · Source `RES-16252` · Matcher prerequisite: parse resistance before wattage. |
| 30 | TL3330AF260QG | SPST_TACTILE_RA, 2 contacts + 2 tabs | 9 | 3 | `E-Switch TL3330AF260QG C778159 datasheet`. Right-angle tactile switch. Check actuator direction, two electrical contacts and mounting tabs. [E-Switch](https://www.e-switch.com/product/tl3330-series-smt-right-angle-tactile-switch/?part-number=TL3330AF260QG) |
| 31 | 10 pF | 0805 | 6 | 3 | `0805 10 pF SMD capacitor` |
| 32 | 30.1 kΩ | 0603 | 6 | 3 | `0603 30.1 kohm SMD resistor` · Source `RES-14690` |
| 33 | 910 Ω | 0603 | 6 | 3 | `0603 910 ohm SMD resistor` · Source `RES-13860` |
| 34 | 0.47 Ω | 0603 | 3 | 3 | `0603 0.47 ohm current sense SMD resistor` |
| 35 | 12.4 kΩ | 0603 | 3 | 3 | `0603 12.4 kohm SMD resistor` · Source `RES-16236` |
| 36 | 450 kΩ | 0603 | 3 | 3 | `0603 450 kohm SMD resistor` |
| 37 | 2.5 kΩ | 0805 | 3 | 3 | `0805 2.5 kohm SMD resistor` |
| 38 | 43 kΩ | 0603 | 5 | 2 | `0603 43 kohm SMD resistor` · Source `RES-07858` |
| 39 | 16 pF | 0402 | 4 | 2 | `0402 16 pF SMD capacitor` |
| 40 | 20 Ω | 0402 | 4 | 2 | `0402 20 ohm SMD resistor` |
| 41 | 600 Ω | 0402 | 4 | 2 | `0402 600 ohm SMD resistor` |
| 42 | 0.05 Ω | 1206 | 4 | 2 | `1206 0.05 ohm current sense SMD resistor` |
| 43 | 14 kΩ | 0603 | 3 | 2 | `0603 14 kohm SMD resistor` |
| 44 | 0.75 Ω | 0805 | 3 | 2 | `0805 0.75 ohm current sense SMD resistor` · Source `RES-08474` · Matcher prerequisite: normalize legacy resistor values and footprints. |
| 45 | ESP32-S2-WROVER | MODULE_ESP32-S2-WROVER | 2 | 2 | `Espressif ESP32-S2-WROVER module datasheet`. Check the module dimensions, pin map and antenna keepout. |
| 46 | 0.27 Ω | 0402 | 2 | 2 | `0402 0.27 ohm current sense SMD resistor` · Matcher prerequisite: normalize legacy resistor values and footprints. |
| 47 | 13 kΩ | 0402 | 2 | 2 | `0402 13 kohm SMD resistor` |
| 48 | 41.2 kΩ | 0402 | 2 | 2 | `0402 41.2 kohm SMD resistor` · Source `RES-15010` |
| 49 | 732 kΩ | 0402 | 2 | 2 | `0402 732 kohm SMD resistor` |
| 50 | 93.1 kΩ | 0402 | 2 | 2 | `0402 93.1 kohm SMD resistor` · Source `RES-17226` |
| 51 | 600 Ω | 0603 | 2 | 2 | `0603 600 ohm SMD resistor` |
| 52 | 93.1 kΩ | 0603 | 2 | 2 | `0603 93.1 kohm SMD resistor` · Source `RES-14393` |
| 53 | 3 Ω | 0805 | 2 | 2 | `0805 3 ohm SMD resistor` |
| 54 | 43 kΩ | 0805 | 2 | 2 | `0805 43 kohm 1% SMD resistor` |
| 55 | 22 MΩ | 0603 | 18 | 1 | `0603 22 Mohm SMD resistor` |
| 56 | APA102-5050 | 5050, six pads | 10 | 1 | `APA102-5050 DIO-13739 SparkFun Qwiic LED Stick datasheet`. Use the Qwiic LED Stick schematic to check the six-pad pin map and confirm the orderable 5 × 5 mm variant. |
| 57 | 110 pF | 0603 | 4 | 1 | `0603 110 pF SMD capacitor` · Matcher prerequisite: normalize leading-decimal capacitor values. |
| 58 | 0.012 Ω | 0603 | 4 | 1 | `0603 0.012 ohm current sense SMD resistor` · Source `RES-14691` |
| 59 | 24 Ω | 0805 | 4 | 1 | `0805 24 ohm SMD resistor` |
| 60 | 33 pF | 0805 | 3 | 1 | `0805 33 pF SMD capacitor` |
| 61 | 0.27 Ω | 0603 | 3 | 1 | `0603 0.27 ohm current sense SMD resistor` · Source `RES-08787` |
| 62 | 105 kΩ | 0805 | 3 | 1 | `0805 105 kohm SMD resistor` |
| 63 | 11 pF | 0402 | 2 | 1 | `0402 11 pF SMD capacitor` |
| 64 | 390 nF | 0402 | 2 | 1 | `0402 390 nF SMD capacitor` |
| 65 | 15 pF | 0805 | 2 | 1 | `0805 15 pF SMD capacitor` |
| 66 | 10.2 kΩ | 0402 | 2 | 1 | `0402 10.2 kohm SMD resistor` · Source `RES-16559` |
| 67 | 499 kΩ | 0402 | 2 | 1 | `0402 499 kohm SMD resistor` |
| 68 | 49.9 kΩ | 0402 | 2 | 1 | `0402 49.9 kohm SMD resistor` |
| 69 | 28 kΩ | 0603 | 2 | 1 | `0603 28 kohm SMD resistor` |
| 70 | 60 Ω | 0603 | 2 | 1 | `0603 60 ohm SMD resistor` |
| 71 | 8.2 Ω | 0603 | 2 | 1 | `0603 8.2 ohm SMD resistor` |
| 72 | 0.3 Ω | 0805 | 2 | 1 | `0805 0.3 ohm current sense SMD resistor` · Source `RES-11622` |
| 73 | 60 Ω | 0805 | 2 | 1 | `0805 60 ohm SMD resistor` |
| 74 | 0.2 Ω | 1206 | 2 | 1 | `1206 0.2 ohm current sense SMD resistor` |
| 75 | ADS7128IRTER | WQFN16 | 1 | 1 | `Texas Instruments ADS7128IRTER WQFN-16 datasheet`. Check the WQFN-16 land pattern and exposed pad. |
| 76 | AS7331-AQFT | AS7331_SNAP | 1 | 1 | `ams OSRAM AS7331-AQFT datasheet package drawing`. Check the optical package and orientation against `AS7331_SNAP`. |
| 77 | BMP585 | LGA9_BMP585_BOS | 1 | 1 | `Bosch Sensortec BMP585 datasheet LGA`. Check the package drawing and pin map against the nine-pad board footprint. |
| 78 | ESP32-C3FH4 | QFN32_5MM | 1 | 1 | `Espressif ESP32-C3FH4 5 mm QFN32 datasheet`. Check the exact chip variant, QFN pin map and exposed pad. |
| 79 | MBR120VLSFT1G | SOD-123 family, two pads | 1 | 1 | `onsemi MBR120VLSFT1G SOD-123FL datasheet`. Check the exact land pattern and diode polarity against the broader `SOD-123` label. |
| 80 | STHS34PF80TR | XDCR_STHS34PF80TR | 1 | 1 | `STMicroelectronics STHS34PF80TR datasheet package drawing`. Check the sensor package, pin map and orientation. |
| 81 | VCNL4030X01-GS08 | VISHAY_VCNL4030X01 | 1 | 1 | `Vishay VCNL4030X01-GS08 datasheet package drawing`. Check the exact ordering suffix, pad map and optical orientation. |
| 82 | 0.75 pF | 0402 | 1 | 1 | `0402 0.75 pF SMD capacitor` |
| 83 | 0.8 pF | 0402 | 1 | 1 | `0402 0.8 pF SMD capacitor` · Source `CAP-13456` |
| 84 | 3 nF | 0402 | 1 | 1 | `0402 3 nF SMD capacitor` · Source `CAP-15130` |
| 85 | 470 nF | 0402 | 1 | 1 | `0402 470 nF SMD capacitor` · Source `CAP-14242` |
| 86 | 390 nF | 0603 | 1 | 1 | `0603 390 nF SMD capacitor` |
| 87 | 680 nF | 0603 | 1 | 1 | `0603 680 nF SMD capacitor` · Source `CAP-16639` |
| 88 | 14 kΩ | 0402 | 1 | 1 | `0402 14 kohm SMD resistor` |
| 89 | 2 MΩ | 0402 | 1 | 1 | `0402 2 Mohm SMD resistor` · Source `RES-15186` |
| 90 | 374 Ω | 0402 | 1 | 1 | `0402 374 ohm SMD resistor` |
| 91 | 453 kΩ | 0402 | 1 | 1 | `0402 453 kohm SMD resistor` |
| 92 | 6 kΩ | 0402 | 1 | 1 | `0402 6 kohm SMD resistor` |
| 93 | 62 kΩ | 0402 | 1 | 1 | `0402 62 kohm SMD resistor` |
| 94 | 715 Ω | 0402 | 1 | 1 | `0402 715 ohm SMD resistor` |
| 95 | 866 Ω | 0402 | 1 | 1 | `0402 866 ohm SMD resistor` |
| 96 | 0.015 Ω | 0603 | 1 | 1 | `0603 0.015 ohm current sense SMD resistor` · Source `RES-16305` |
| 97 | 124 kΩ | 0603 | 1 | 1 | `0603 124 kohm SMD resistor` · Source `RES-14395` |
| 98 | 1.4 MΩ | 0603 | 1 | 1 | `0603 1.4 Mohm SMD resistor` |
| 99 | 16.2 kΩ | 0603 | 1 | 1 | `0603 16.2 kohm SMD resistor` · Source `RES-12187` |
| 100 | 169 kΩ | 0603 | 1 | 1 | `0603 169 kohm SMD resistor` · Source `RES-14394` |
| 101 | 213 kΩ | 0603 | 1 | 1 | `0603 213 kohm SMD resistor` · Source `RES-14261` |
| 102 | 2.49 kΩ | 0603 | 1 | 1 | `0603 2.49 kohm SMD resistor` |
| 103 | 2.55 kΩ | 0603 | 1 | 1 | `0603 2.55 kohm SMD resistor` · Source `RES-11227` |
| 104 | 360 kΩ | 0603 | 1 | 1 | `0603 360 kohm SMD resistor` |
| 105 | 365 kΩ | 0603 | 1 | 1 | `0603 365 kohm SMD resistor` · Source `RES-14262` |
| 106 | 370 kΩ | 0603 | 1 | 1 | `0603 370 kohm SMD resistor` |
| 107 | 453 kΩ | 0603 | 1 | 1 | `0603 453 kohm SMD resistor` · Source `RES-14466` |
| 108 | 487 kΩ | 0603 | 1 | 1 | `0603 487 kohm SMD resistor` |
| 109 | 4.3 Ω | 0603 | 1 | 1 | `0603 4.3 ohm SMD resistor` |
| 110 | 59 kΩ | 0603 | 1 | 1 | `0603 59 kohm SMD resistor` |
| 111 | 590 Ω | 0603 | 1 | 1 | `0603 590 ohm SMD resistor` |
| 112 | 5 Ω | 0603 | 1 | 1 | `0603 5 ohm SMD resistor` |
| 113 | 6 kΩ | 0603 | 1 | 1 | `0603 6 kohm SMD resistor` |
| 114 | 68.1 kΩ | 0603 | 1 | 1 | `0603 68.1 kohm SMD resistor` · Source `RES-09380` |
| 115 | 732 kΩ | 0603 | 1 | 1 | `0603 732 kohm SMD resistor` |
| 116 | 787 Ω | 0603 | 1 | 1 | `0603 787 ohm SMD resistor` · Source `RES-11228` |
| 117 | 806 kΩ | 0603 | 1 | 1 | `0603 806 kohm SMD resistor` |
| 118 | 875 kΩ | 0603 | 1 | 1 | `0603 875 kohm SMD resistor` |
| 119 | 87.6 kΩ | 0603 | 1 | 1 | `0603 87.6 kohm SMD resistor` |
| 120 | 0.22 Ω | 0805 | 1 | 1 | `0805 0.22 ohm current sense SMD resistor` · Source `RES-09883` |
| 121 | 6 Ω | 0805 | 1 | 1 | `0805 6 ohm SMD resistor` |
| 122 | 920 kΩ | 0805 | 1 | 1 | `0805 920 kohm SMD resistor` |
| 123 | 0.12 Ω | 1206 | 1 | 1 | `1206 0.12 ohm current sense SMD resistor` · Source `RES-17192` |
| 124 | 0.058 Ω | 2512 | 1 | 1 | `2512 0.058 ohm current sense SMD resistor` |

For board IDs, reference designators, source values and footprint evidence, see the [catalogue additions audit](catalog_additions.csv) and [per-reference audit](missing_parts.csv).

## 6 December audit additions

The following candidates extend the queue without changing existing rank numbers or completion records. Counts are from the 6 December audit of 904 board reports, before matcher fixes; confirm numbered pads against board symbols. Candidates described as pending variant identification require evidence before creating a record.

The audit also revisits existing queue entries: MCP73831T-2ACI/OT (rank 1; 49 boards, 49 placements), DMG2305UX-7 (rank 2; 24 boards, 37 placements), PRTR5V0U2F (rank 13; 19 boards, 20 placements), NCP1117ST50T3G (rank 17; 8 boards, 8 placements), and SK6805 1515 (rank 14; 28 boards, 28 placements). For the latter, verify emitting face, data direction, pad order and complete ordering code.

| Rank | Component | Boards | Placements | Checks from 6 December audit |
|---:|---|---:|---:|---|
| 125 | **MBT3904DW1T1** dual NPN transistor | 14 | 15 | Verify both transistor pinouts in SC70-6 and retain the ordering suffix. |
| 126 | **XC6222B331MR-G** 3.3 V regulator | 6 | 8 | Verify enable polarity and all five pins on the SOT-23-5 footprint. |
| 127 | **CUSB31-CFM2AX-01-X** USB-C receptacle | 61 | 61 | Find the supplier drawing for this Adafruit land pattern. Compare contacts, shell stakes and cutout with existing OOMP receptacles. |
| 128 | **KMR2** tactile switch | 58 | 73 | Establish force, grounding option and land pattern. The count excludes RKB2, slim and conflicting 6 mm records. |
| 129 | **MIC5225**, fixed 3.3 V | 38 | 38 | Resolve the ordering suffix and confirm the five-lead pinout. Count other output voltages separately. |
| 130 | **4UCON 20329** micro-USB connector | 34 | 34 | Compare the original and V2 lands with the drawing and the existing RocketScream connector. |
| 131 | **MBR120**, SOD-123 | 24 | 28 | Verify the suffix, polarity and termination. The count covers the SOD-123 sites only. |
| 132 | **DMG2307L** MOSFET | 18 | 18 | Resolve the ordering suffix and check gate, source and drain. |
| 133 | **DMG3415U**, SOT-23 | 16 | 21 | Start with explicit −7 examples and compare rotated footprints. Count the DFN version separately. |
| 134 | **MAX17048** battery gauge | 15 | 15 | Check package dimensions and the exposed pad across the DFN variants. |

The USB-C land-pattern name is present in the [Adafruit source schematic](https://github.com/adafruit/Adafruit-USB-C-Downstream-Breakout/blob/master/Adafruit%20USB%20Type%20C%20Downstream%20Breakout%20rev%20B.sch). The [KMR2 datasheet](https://www.littelfuse.com/assetdocs/littelfuse-ck-tactile-kmr2-series-datasheet?assetguid=f782bfc7-b600-4ab5-8c8d-a2a094a642e3) distinguishes actuation force and grounding options.

The audit also notes that AP2127K-3.3 already has a catalogue record and that BAT20J needs its manufacturer field reconciled; see the [ST BAT20J datasheet](https://www.st.com/resource/en/datasheet/bat20j.pdf). These are existing-record reviews, not new intake entries.
