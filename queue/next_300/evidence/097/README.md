# 097 · SparkFun IC-11984

**Display candidate only. Hold assembly.** [Microchip Direct](https://www.microchipdirect.com/product/AT97SC3204T-X2A1B-10) identifies AT97SC3204T-X2A1B-10 as the commercial TWI device. [Atmel 8728D](../../../../config/zcode_part_details/electronic_ic_trusted_platform_module_i2c_tssop_28_microchip_at97sc3204t_x2a1b_10/datsheet.pdf) p. 1 section 2 specifies 28-lead 4.4 mm TSSOP, 0 to 70 °C. This is an ordering addendum. It does not supply the pin table or operating limits. The device is NRND. [Capture](datasheet.json)

## Board evidence

The upstream [CryptoCape schematic](https://github.com/sparkfun/CryptoCape/blob/master/Hardware/cryptocape.sch) and [board](https://github.com/sparkfun/CryptoCape/blob/master/Hardware/cryptocape.brd) and [CryptoShield schematic](https://github.com/sparkfun/CryptoShield/blob/master/Hardware/cryptoshield.sch) and [board](https://github.com/sparkfun/CryptoShield/blob/master/Hardware/cryptoshield.brd) matched all four SHA-256 values in the guide when checked in the browser. TPM1 and U6 agree on all 28 pin names. Both boards put SDA on 1, SCL on 2, GND0 on 4, reset on 16 and clock on 21. Historical purchasing suffix unknown.

The pads are 0.80 × 0.25 mm at **0.6604 mm pitch**. The scene uses KiCad TSSOP-28 at 0.65 mm pitch. Check the 0.1352 mm difference across 13 intervals before fitting.

The [SparkFun guide](https://learn.sparkfun.com/tutorials/crypto-shield-hookup-guide/all#atmel-at97sc3204t-trusted-platform-module) describes documentation restrictions. The [CryptoShield](https://cdn.sparkfun.com/r/600-600/assets/parts/1/0/3/1/2/13183-01.jpg) and [CryptoCape](https://core-electronics.com.au/media/catalog/product/cache/207e23213cf636ccdef205098cf3c8a3/c/r/cryptocape__dev-12773__02.jpg) photographs show marked packages. Neither reliably establishes the complete code. The [Microchip artwork](https://media.microchip.com/assets/8/e/b/9/61df5fb45f757caadda5826c42e4.xl.png) supplies illustrative AT97SC3204T lettering. Use the lower-left index when reading. Omit logos, suffixes and production codes.

[JLC C1554419](rejected.json) and [C610531](alternate.json) both served the same [Atmel 5295ES summary](rejected.pdf). Its LPC interface is wrong for these boards. Page 5 is useful only as a mechanical comparison for the 28X1 package. Confirm the dimensions on the TWI variant. Obtain the SparkFun purchasing suffix and a permitted I²C variant drawing and pin table. Do not infer the part from an LPC summary or reprint production codes.
