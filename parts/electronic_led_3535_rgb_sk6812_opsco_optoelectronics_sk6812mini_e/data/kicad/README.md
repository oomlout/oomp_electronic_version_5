# KiCad assets: electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_e



## Review

- OPSCO SK6812MINI-E-012 Rev B/1 pp4-5, cached tmp/display_render/terra_backfill/C5149201.pdf (https://www.lcsc.com/product-detail/C5149201.html), gives pins 1 GND, 2 DIN, 3 VDD, 4 DOUT and a 3.2 x 2.8 x 1.78 mm body with general +/-0.1 mm tolerance, contrary to the legacy 3535 name and previous WS2812B pin mapping. The listed -012 is an internal manufacturer code; confirm it applies to the ordered SK6812MINI-E. Official LED:SK6812MINI-E has matching pin functions, and LED_SMD:LED_SK6812MINI-E_3.2x2.8mm_P1.5mm_ReverseMount has corresponding bottom-view pad numbers. The datasheet recommends four 1.8 x 0.82 mm lands with 0.68 mm gap, whereas that footprint has 1.35 x 0.82 mm lands on 1.5 mm pitch. Establish whether the shorter, outward-shifted lands are acceptable, and verify the routed reverse-mount cutout, manufacturing tolerances and assembly fit against the exact device before release. The known footprint is guarded and fallback is disabled. Generator pin names were corrected to the manufacturer table; legacy identity and dimensions remain pending reconciliation.
- Official symbol master unavailable: not selected
- Official machine_solder footprint unavailable: not selected
- Official hand_solder footprint unavailable: not selected

Silkscreen code: `V0UIZY`. Source provenance: [manifest](manifest.yaml).

Derived from the [official KiCad libraries](https://www.kicad.org/libraries/license/).
