# 1206 resettable fuse review

**Nine placements, no approved substitutions.** Four boards have a 500 mA candidate to evaluate. UBW32 needs a separate 250 mA search. Three Metro boards omit the current, and EasyDuino gives only a supplier code. Keep the [catalogue part](../parts/electronic_fuse_1206_resettable/README.md) generic.

## What each board protects

The [board records](part_board_decisions.csv) give project IDs, pad numbers and net names. For the eight EAGLE designs I checked the device and value in `data/source_eagle.sch` and traced both pads in `data/source_eagle.brd`. EasyDuino uses `data/kicad_file.kicad_sch` and `data/kicad_file.kicad_pcb`. The paths below identify connected components. A current label alone does not distinguish hold current from trip current.

| Board | Label | Connections across the fuse | Decision |
| --- | --- | --- | --- |
| Circuit Playground Express F1 | 6V+ 500mA | D1 and D2 cathodes → N$3 → F1 → VCC, including U3 and IC2 | The candidate clears the stated 6 V minimum. Check both power paths and peak board load. |
| Grand Central M4 Express F2 | 500mA | X3 VBUS → F2 → USBVCC at TR1 | Check the USB input current before the power switch. |
| Metro 328 THM LDO F2 | 500mA | X3 VBUS → F2 → USBVCC at T1 and U4 | Include the FT231X and LED load on USBVCC. |
| USB Serial Character LCD F1 | 500mA | USB pin 1 → VBUS → F1 → +5V at IC2 and JP1 | Include display and backlight loads. The connector is on pad 2. |
| SparkFun UBW32 MX460 F1 | 250mA PTC Fuse | PWR_SEL pins 2 and 5 → N$2 → F1 → 5V at U2, J3 and J4 | Check every selector setting. The EAGLE resistor device carries a fuse value. No 250 mA row in the 1206 table below. |
| Metro M7 AirLift F2 | FUSE | X4 → VBUS_UNFUSE → F2 → VBUS at TR1 and IC2 | Obtain the AirLift assembly BOM or measure the load over the operating range. |
| Metro M7 microSD F2 | FUSE | X4 → VBUS_UNFUSE → F2 → VBUS at TR1 and IC2 | Check the microSD assembly separately, including startup. |
| Metro RP2040 F2 | FUSE | X3 → VBUS_UNFUSE → F2 → VBUS at TR1 | Confirm current from this assembly's BOM or design requirements. |
| EasyDuino ATmega328P F1 | Polyfuse | J1 → /Vbus → F1 → /Vbus_f at U1, D1 and D3 | Both KiCad files specify [LCSC C70077](https://www.lcsc.com/product-detail/C70077.html). Verify its manufacturer code, ratings and pad drawing before using it. |

## What the archived sheet supports

The [Tyco Electronics PolySwitch catalogue](../parts_source/electronic_fuse_1812_resettable_littelfuse_minismdc020f_2/datasheet.pdf#page=6) includes a **nanoSMDC 3216 / 1206** section within the same document as the 1812 range. The following numbers apply only to **nanoSMDC050F/13.2**. Check the current revision and orderable suffix before sourcing.

| Check | Value | PDF location |
| --- | --- | --- |
| Hold current | 500 mA at 25 °C, 440 mA at 40 °C, 350 mA at 60 °C, 240 mA at 85 °C | [p. 4, table S2](../parts_source/electronic_fuse_1812_resettable_littelfuse_minismdc020f_2/datasheet.pdf#page=4) |
| Room temperature | 1.10 A trip, 13.2 V DC maximum, 100 A maximum fault current | p. 6, table S3 |
| Maximum time to trip | 0.10 s at 8 A. Lower fault currents need a separate timing check. | p. 6, table S3 |
| Resistance | 0.20 Ω minimum, 0.75 Ω R1 maximum | p. 6, table S3 |
| Body | 3.00–3.40 mm long, 1.37–1.80 mm wide, 0.50–0.74 mm high | p. 8, table S4 |

**If 500 mA must flow continuously at 40 °C, reject this candidate.** Its specified hold current is 60 mA short. At 25 °C it leaves no current margin. Confirm ambient temperature at the device, startup current, voltage drop, worst-case voltage and available fault current. Check that the trip curve protects the downstream path in time. Never infer the trip current by doubling a board label.

## Copper pads

Dimensions in mm. Length runs along the axis joining pad centres. The inner gap is centre spacing minus pad length.

| Layout | Pad length × width | Centre spacing | Inner gap |
| --- | ---: | ---: | ---: |
| [nanoSMDC050F/13.2 recommendation](../parts_source/electronic_fuse_1812_resettable_littelfuse_minismdc020f_2/datasheet.pdf#page=15), table S6 and figure S16 | 1.000 × 1.600 | 3.000 | 2.000 |
| Eight EAGLE R1206 layouts | 1.600 × 1.803 | 2.844 | 1.244 |
| EasyDuino and [machine solder](../parts/electronic_fuse_1206_resettable/data/kicad/machine_solder/electronic_fuse_1206_resettable.kicad_mod) | 1.250 × 1.750 | 2.800 | 1.550 |
| [Hand solder](../parts/electronic_fuse_1206_resettable/data/kicad/hand_solder/electronic_fuse_1206_resettable.kicad_mod) | 1.425 × 1.750 | 2.975 | 1.550 |

All three actual land patterns differ from the recommendation. Check terminal overlap, solder paste and thermal behaviour for the chosen device before approving a build. The original boards and both library footprints are unchanged.
