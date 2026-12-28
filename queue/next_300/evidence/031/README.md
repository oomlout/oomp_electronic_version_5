# HDMI Type A, Molex 47151-0001

[Drawing](drawing.pdf) · [Molex source](drawing.json) · [Alternate drawing](alternate.pdf) · [Alternate source](alternate.json)

Sheet 6 of SD-47151-001 selects the first row, with A 1.80 mm and B 2.20 mm. Sheet 1 shows the slots and the moulded series number on the mating face. The display geometry carries the digits. The empty texture field leaves the metal roof bare. The original order is obsolete. Retain the supplier drawings for local review and check redistribution rights before publishing.

The nine board records all use 0.25 mm signal lands spaced 0.50 mm apart and ground all four shell tabs. The Molex drawing specifies 0.30 mm lands. The board import records list a round drill at each tab. Six matching original Eagle files also contain slot contours on the Dimension or Milling layer. Check these against plated slots in actual fabrication files before assembly.

| Adafruit board | Reference | Imported drill | Original contour | Decision |
|---|---|---:|---|---|
| 5 inch HDMI Backpack | X1 | 0.90 | Dimension, 0.90 wide | Molex candidate |
| 7 inch HDMI Backpack | X1 | 0.90 | Unchecked | Verify outline |
| DVI Breakout | X1 | 0.60 | Unchecked | Hold for slots |
| DVI Sock for Pico | X2 | 0.60 | Unchecked | Separate C138388 review |
| Feather RP2040 DVI | X2 | 0.60 | Milling, 0.60 wide | Separate C138388 review |
| Fruit Jam | X7 | 0.60 | Milling, 0.60 wide | Separate C138388 review |
| RP2350 HSTX to DVI | X1 | 0.60 | Milling, 0.60 wide | Separate C138388 review |
| SMT Breakout | X1 | 0.60 | Milling, 0.60 wide | Hold for slots |
| TFP401 HDMI to 40 pin | X1 | 0.90 | Dimension, 0.90 wide | Molex candidate |

All dimensions in mm. C138388 resolves to BOOMELE HDMI-001 19PCBTP. Its 01-010034 drawing also calls for 0.90 mm wide slots, with front depth 2.10 mm versus Molex 1.70 mm. It cannot support an automatic alias. No BOM, assembly or project mapping changed.
