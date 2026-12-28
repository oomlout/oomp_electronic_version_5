# 206 · Waytronic WTV020SD-20SS on SparkFun WIG-11125 IC1

**Display candidate only. Hold assembly.** [Jotrin](https://www.jotrin.com/product/parts/WTV020SD-20SS) lists WT WTV020SD-20SS in SSOP20. The left device in the [supplier photograph](https://www.jotrin.com/productFiles/b/202310/bc10d2ff-d7f3-46b1-81ca-0fa7cb46810f.webp) has ten leads on each long side, an oval WT mark, the part line and an index dimple at lower left. The 800 × 800 file has SHA-256 `f6bc6b331b7e22ef9f2a3fbf9e76d03ab082f4f15ee3734e46cf321d71074234`. Compare the left device around (290, 400) with the board photograph below. Use only the part line. The photos support the appearance of these samples. The manufacturer has not specified a permanent marking rule.

## Board and document cross-check

The guide says WTV020SD-20S. The [board photograph](https://mgsl.in/cdn/shop/products/11125-02G6Em8UZHUAXq8.jpg?v=1701977647&width=3840) from the [WIG-11125 listing](https://mgsl.in/products/sfes-wig-11125) appears to read **WTV020SD-20SS**. Inspect the area from (254, 256) to (349, 351) in the 600 × 600 original rotated 90° counterclockwise. Pin 1 is at lower left when readable. The file SHA-256 is `54295bac538b679182f593ed8d1fcf1e97b540a91c325a2ca6d7684cc2ed051b`. Leave out the logo and all production lines.

The [Waytronic family manual](../../../../config/zcode_part_details/electronic_ic_audio_sd_card_player_ssop_20_waytronic_wtv020sd_20ss/datsheet.pdf) p. 18 shows the internal U1 circuit. Page 26 offers the bare 20S. Page 23 specifies **1.27 mm SOP**. The guide has **0.65 mm SSOP** with rows 7.8 mm apart and pads 0.8128 × 0.4064 mm. The [original board](https://github.com/sparkfun/Audio-Sound_Breakout-WTV020SD/blob/master/hardware/Audio-Sound_Breakout-v10.brd) and [schematic](https://github.com/sparkfun/Audio-Sound_Breakout-WTV020SD/blob/master/hardware/Audio-Sound_Breakout-v10.sch) were verified through the browser. Both SHA-256 hashes matched the guide. IC1 uses SparkFun IC-11012 and the SSOP_20 library pattern. The [source record](../../../../config/zcode_part_details/electronic_ic_audio_sd_card_player_ssop_20_waytronic_wtv020sd_20ss/working.yaml) uses SparkFun pin names and keeps uncertain signal directions passive. The manual labels pin 17 REST. SparkFun calls it RESET. Do not transfer the 16-pin module ratings. [Original capture](family.json) · [Source and supplier details](datasheet.json)

The KiCad SSOP-20 display body is 5.3 × 7.2 mm with a total envelope of 7.8 × 7.2 × 2.1 mm. The library lands measure 1.90 × 0.40 mm at X ±3.50 mm. The SparkFun pads are centred at X ±3.90 mm. Both use 0.65 mm pitch with no exposed land. Confirm actual toe overlap, body dimensions, pinout, supply limits and programmed playback mode before building. Keep IC-11012 and the 20S source value out of automated aliases.

| Pins | Waytronic U1 in order | SparkFun board nets in order |
|---|---|---|
| 1–5 | P03, P04, P05, P06, P07 | PREV, DCLK, DIN, BUSY, PLAY |
| 6–10 | VCC, SPK_P, SPK_N, NC, PAD_EQO | 3.3V, SPK+, SPK−, open, PWM |
| 11–15 | PAD_EQI, GND, VPP, VDD, P10 | N$2, GND, N$1, 3.3V, SDDO |
| 16–20 | P11, reset, P00, P01, P02 | SDCK, RESET, SDCS, SDDI, NEXT |

This comparison identifies the circuit family. The photograph alone cannot establish interchangeability.
