# Rank 157 · SparkFun GP-2106 U1

The [breakout](https://github.com/sparkfun/GP-2106_Breakout) uses an external receiver. The [archived GPS-11010 listing](https://core-electronics.com.au/ribbon-connector-gp-2106.html) identifies a six-contact ZIF socket and cites e58012017.pdf. Its CloudFront link returned a gateway error. The SparkFun search index identifies that document as the Hirose FH34(S) family. Do not treat the search result as an order code or a saved drawing.

The [captured Hirose FH34SRJ catalogue](datasheet.json) supports a current catalogue choice, FH34SRJ-6S-0.5SH(50). The pad sizes and centres on page 4 agree with both U1 references. Subtract 1.55 mm from the supplied Y coordinates for the new footprint. The hold-downs land at (±2.25, 0.95) mm. Use the manufacturer's contact numbers with the rear anchors below the row.

| Contact | X in mm | Breakout | Evaluation |
|---|---:|---|---|
| 1 | 1.25 | TX | TX_O |
| 2 | 0.75 | RX | RX_I |
| 3 | 0.25 | ONOFF | ONOFF_I |
| 4 | −0.25 | 1PPS | 1PPS_I |
| 5 | −0.75 | GND | GND |
| 6 | −1.25 | VCC | 1.8V |

Confirm actual tail orientation, contact order and 1.8 V supply before connection. Dual-sided contact does not prevent reversed insertion. The receiver drawing and historical socket order remain unconfirmed. Page 4 sets a common outer edge for the 0.80 mm copper and 0.65 mm stencil openings. The aperture centre moves 0.075 mm towards negative Y.
