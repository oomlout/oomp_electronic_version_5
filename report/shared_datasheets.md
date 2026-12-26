# Shared datasheet review

26 December 2026 · [Updated priorities](part_priorities.md) · [Full audit](part_completeness.md) · [Review records](../config/shared_datasheets.json)

Of 121 incomplete parts with confirmed usage, a shared PDF and only a link gap, **115 went from 94 to 100**. These parts appear in **749 distinct projects** and **7,280 placements**. Six capacitor variants remain open. The review excluded queued parts.

| Measure | Before | After |
| --- | ---: | ---: |
| Complete parts out of 3,208 | 944 | 1,059 |
| Complete share | 29.4% | 33.0% |
| Mean score | 87.1 | 87.3 |
| Ranked parts with gaps | 282 | 167 |
| Placements of ranked parts with gaps | 11,655 | 4,375 |

## Which sheets apply

Each link names the preferred manufacturer part number and cites a PDF page. Generic alternatives require their own checks. The catalogue keeps a single copy of each shared PDF.

| Sheet | Published | Evidence |
| --- | ---: | --- |
| [UNI-ROYAL thick film resistors](../parts_source/electronic_resistor_0402_0_ohm/datasheet.pdf) | 101 | Decoded package, power, tolerance and resistance using page 2. Checked the 1% ranges on page 4 and the 0805 jumper on page 5. |
| [Samsung MLCC](../parts_source/electronic_capacitor_0402_100_nano_farad/datasheet.pdf) | 10 | Checked the part number through the control code in the product tables on pages 19–21, 25 and 27. Page 4 explains the packaging suffix. |
| [Fenghua general MLCC](../parts_source/electronic_capacitor_0402_100_pico_farad/datasheet.pdf) | 4 | Matched size, dielectric, capacitance and 50 V rating against pages 6, 7 and 11. |

## Six variants need better evidence

These six appear in 150 distinct projects. Seek a current manufacturer sheet for each preferred order code. The first five lack an exact match in the saved November 2015 Samsung catalogue. The Fenghua 0402 table lists 8.2 pF where the part calls for 8 pF.

| Part | Preferred MPN | Projects |
| --- | --- | ---: |
| [100 nF 0805](../parts/electronic_capacitor_0805_100_nano_farad/) | CL21B104KCFNNNE | 73 |
| [10 µF 0603](../parts/electronic_capacitor_0603_10_micro_farad/) | CL10A106KP8NNNC | 56 |
| [2.2 µF 0402](../parts/electronic_capacitor_0402_2_2_micro_farad/) | CL05A225MQ5NSNC | 19 |
| [470 nF 0805](../parts/electronic_capacitor_0805_470_nano_farad/) | CL21B474KBFNNNE | 5 |
| [47 µF 1206](../parts/electronic_capacitor_1206_47_micro_farad/) | CL31A476MPHNNNE | 2 |
| [8 pF 0402](../parts/electronic_capacitor_0402_8_pico_farad/) | 0402CG8R0C500NT | 1 |

## Recommended next work

The first nine ranked parts all need structured pins. Check the 23 straight headers against their drawings and KiCad pads, starting with the six-pin variant. Then check the 20 generic LEDs against the [polarity convention](../kicad_agents/ASTRA_PART_INTAKE.md#generic-two-terminal-indicator-leds), starting with red and green 0603. Together these two batches appear in **780 distinct projects** and **3,062 placements**. The [4.7 µF 0603 capacitor](../parts/electronic_capacitor_0603_4_7_micro_farad/) is the highest-ranked part needing both ratings and datasheet research.
