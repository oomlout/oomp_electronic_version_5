# KiCad assets: electronic_led_1010_rgb_ws2812b_xinglight_1010rgbc



## Review

- Xinglight XL-1010RGBC-WS2812B datasheet p11, linked by the exact C5349953 listing (https://datasheet.lcsc.com/datasheet/pdf/61bc6c9c567c27d05ec28078af87ff60.pdf?productCode=C5349953; cached tmp/terra_cad/sheets/xinglight_1010.pdf), specifies 1 DOUT, 2 VDD, 3 GND, 4 DIN, a 1.0 x 1.0 x 0.8 mm body and recommended lands with 0.45 mm height and 0.4 mm gaps; the land width is not explicitly dimensioned. General mechanical tolerance is +/-0.1 mm. The listing names XL-1010RGBC-2812B, omitting WS in the datasheet title; confirm the exact ordering equivalence. The old source assigns 1 VDD and 2 DOUT; generator and records now follow the distributor-linked drawing pending suffix confirmation. The official LED:WS2812B symbol uses the old numbering, and the nearby LED_SMD:LED_SK6812_EC15_1.5x1.5mm has 0.5 mm pads on 0.9 mm pitch and represents a different body and orientation. Those candidates are guarded. Find a verified compatible symbol and footprint, validate numbered pad orientation and maximum body/assembly clearance, and confirm the ordering suffix. Fallback disabled.
- Official symbol master unavailable: not selected
- Official machine_solder footprint unavailable: not selected
- Official hand_solder footprint unavailable: not selected

Silkscreen code: `7UG67B`. Source provenance: [manifest](manifest.yaml).

Derived from the [official KiCad libraries](https://www.kicad.org/libraries/license/).
