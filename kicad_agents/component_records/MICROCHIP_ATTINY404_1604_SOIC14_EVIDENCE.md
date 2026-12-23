# Microchip ATtiny404-SSNR and ATtiny1604-SSNR SOIC-14 review

Microchip [ATtiny204/404 datasheet DS50002687A](https://ww1.microchip.com/downloads/en/DeviceDoc/50002687A.pdf),
cached as `tmp/terra_cad/sheets/attiny404_full.pdf`, lists ATtiny404-SSNR
as 14-pin SOIC150 on PDF p11 and shows the pinout on pp13–14. Microchip
[ATtiny804/1604 datasheet DS40002028A](https://ww1.microchip.com/downloads/en/DeviceDoc/ATtiny804_1604-Data-Sheet-40002028A.pdf),
cached as `tmp/terra_cad/sheets/attiny1604.pdf`, lists ATtiny1604-SSNR in
the same 14-pin package on p12 and shows the pinout on pp14–15. Both
have VDD, PA4, PA5, PA6, PA7, PB3, PB2, PB1, PB0, PA0/RESET/UPDI,
PA1, PA2, PA3 and GND on pins 1–14 respectively. The matching installed
device-specific KiCad symbols have the right numbering; a guarded adjustment
changes the supply label from VCC to the manufacturer's VDD.

The device-specific TU Rev D package drawings (404 p527 and 1604 p531)
give 8.55–8.75 mm body length, 3.8–4.0 mm width, 5.8–6.2 mm lead span,
1.27 mm pitch, and height up to 1.75 mm. Mold protrusions can extend
0.15 mm per end and interlead flash 0.25 mm per side. Microchip's online
C04-065-SL Rev D drawing is cached in `tmp/terra_cad/sheets/attiny404_pkg0.pdf`
and `attiny404_pkg1.pdf`; the matching recommended C04-2065-SL land pattern
is in `attiny404_pkg2.pdf`, with 1.55 × 0.60 mm pads, 1.27 mm pitch and
5.40 mm row-centre spacing. The generated footprint follows that pattern.
Its ±3.75 × ±4.80 mm courtyard encloses the recommended lands and the older
device-specific maximum body including protrusions plus 0.25 mm clearance.
Official silkscreen is accepted under owner rule; no separate hand-solder
pattern is selected.
