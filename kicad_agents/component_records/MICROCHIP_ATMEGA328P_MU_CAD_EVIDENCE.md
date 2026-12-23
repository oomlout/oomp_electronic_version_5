# Microchip ATmega328P-MU CAD evidence

The catalogue taxonomy names ATmega328P-MU and a 5 x 5 mm QFN, but has no separately recorded purchasing code or distributor. Confirm the purchased order code before treating the physical component as identified.

Microchip ATmega328/P DS40001984A, page 11, lists ATmega328P-MU as package 32M1-A. Page 17, figure 5-4, gives the 32-pin MLF pinout and states that its bottom pad should be soldered to ground. Page 437 gives the 32M1-A dimensions: 5.0 mm nominal body, 5.10 mm maximum, 0.50 mm pitch, and 3.10 mm nominal exposed pad.

The official KiCad `MCU_Microchip_ATmega:ATmega328P-M` symbol's numbered leads match figure 5-4; its conventional pad 33 is GND. Pins 5, 21 and 33 are passive and stacked at the visible GND pin 3, and pin 6 is stacked at VCC pin 4. An actual KiCad CLI schematic-to-netlist export confirms all four GND pins and both VCC pins appear on their respective connected nets; AVCC remains separate. This symbol is approved independently of a footprint.

Outstanding: confirm purchasing identity; independently verify the candidate footprint's peripheral land and mask, exposed-pad copper and paste apertures, numbered exposed pad, and courtyard against package and manufacturing evidence. The former body-to-silkscreen objection is waived under the owner's default-official-silkscreen rule. Project fallback remains disabled and no footprint is approved.
