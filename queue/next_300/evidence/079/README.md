# Rank 079 · SDMMC06132

**Candidate only.** The [TE selection guide](datasheet.json) gives a 26.60 × 25.00 mm push-pull standard SD connector with locating posts. The [DigiKey listing](https://www.digikey.be/en/products/detail/te-connectivity-amp-connectors/2041021-4/2571151) was indexed with a 3.30 mm above-board height. Confirm that dimension and the spring, latch and shell geometry from the current 2041021 drawing before mechanical use. The display approximation uses the fabrication outline in KiCad’s SD_TE_2041021 footprint, which cites revision B. The exact KiCad STEP file was absent locally.

## Compare the three boards

The right 1.60 mm hole aligns at X 9.50, Y 2.10 mm by adding 11.275 mm to every KiCad Y coordinate. No rotation is needed. The 1.10 mm hole then lies 0.10 mm to the right of the board drill. Confirm the two peg diameters and tolerances. With this alignment the 11 terminal centres are within 0.055 mm in X and 0.20 mm in Y. Their pad lengths differ.

| Feature | TE footprint in board coordinates, mm | Original, mm |
|---|---|---|
| Right and left drills | (9.50, 2.10), (−11.50, 2.10) | (9.50, 2.10), (−11.60, 2.10) |
| Switches CD and WP | (−11.055, −0.70), (−12.255, −0.70) | (−11.00, −0.90), (−12.20, −0.90) |
| Rear left and right shell | (−13.65, 1.10), (11.45, 1.10) | (−13.90, 1.00), (11.70, 0.90) |
| Front left and right shell | X ±13.65, Y 22.60 | X −13.80 and 14.10, Y 21.80 on one board and 23.07 on two |

SPI wiring on all three uses CS, MOSI, ground, 3.3 V, clock, ground and MISO in order on contacts 1–7. Contacts 8 and 9 are unused. Check the two switch functions and the shell continuity before mapping. The legacy boards ground GP and GP3 and leave GP2 and GP4 open. TE uses one SH number for all four.

A [third-party BOM](https://www.5volts.ch/pages/rlv12v2/040-rlv12-breakout/) associates the same library value with a Yamaichi footprint. The [Yamaichi guide](https://www.farnell.com/datasheets/1683662.pdf) shows a different 28.00 × 30.50 mm push-eject connector. It does not establish the Adafruit purchase order.
