# MDD SM4007PL CAD review

The local [MDD SM4001PL–SM4007PL datasheet](../../parts_source/electronic_diode_rectifier_sod_123fl_mdd_microdiode_semiconductor_sm4007pl/datasheet.pdf), revision 2025A4, identifies the exact SM4007PL as a 1 A, 1000 V single rectifier in SOD-123FL. Page 1 shows the body polarity stripe on the cathode side. The `Device:D` symbol uses pin 1 K and pin 2 A; the footprint's pin 1 and cathode marker are on the same side. MDD marks polarity rather than assigning numeric physical pin labels; numbering follows the paired KiCad convention.

MDD page 3 suggests square 1.2 × 1.2 mm lands at 3.2 mm centres, with a 4.4 mm overall span. A guarded adaptation of `Diode_SMD:D_SOD-123F` uses those lands, and moves the cathode silkscreen bar out to x = -2.4 mm so it clears the enlarged copper. The courtyard extends to x = ±2.50 mm, y = ±1.25 mm: it covers the 4.4 mm land span and page 1's 3.0 × 2.0 mm maximum body and 4.0 mm maximum lead span with at least 0.25 mm margin. Stock fabrication graphics and model are retained. There is no separate extended hand-solder footprint.

Project fallback is disabled. The manufacturer's suggested layout is a reference; board fabrication, current, thermal behavior and assembly process still require the designer's review for the intended application.
