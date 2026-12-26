# MY1690X-16S audio IC review

The legacy record names `MY Semi`, while the available
[MY1690X-16S user manual V1.1](https://docs.sparkfun.com/SparkFun_Audio_Player_Breakout_MY1690X-16S/assets/component_documentation/MY1690X%E2%80%9116S%20MP3%20Decoder%20IC%20User%20Manual.pdf)
is headed by Shenzhen Maiyou Technology. Confirm the manufacturer relationship
and purchased orderable part before assigning the manual to this catalogue
entry. The cached manual is `tmp/terra_cad/sheets/my1690x.pdf`.

Page 3 lists 1 DACR, 2 BUSY, 3 GND, 4 DC5V, 5 3V3, 6 SD_CLK,
7 SD_CMD, 8 SD_DAT, 9 VCOM, 10 DM, 11 DP, 12 RX, 13 TX, 14 AGND,
15 VPN and 16 DACL. Pin 5 is an LDO output: the manual calls for a local
1 µF capacitor and says not to connect it to another 3.3 V supply. Pins 9 and
15 also require local 1 µF capacitors. The [approved symbol](../../parts/electronic_ic_audio_audio_player_so_16_my_semi_my1690x_16s/data/kicad/README.md)
uses this pin table and identifies pin 5 as an LDO output. Approval covers
the schematic function only. The manufacturer relationship remains unverified.

Page 12 specifies a SOP16 body 9.70–10.30 × 3.75–4.15 mm, lead width
0.30–0.55 mm, overall span 5.70–6.30 mm, and pitch `e` 1.15–1.39 mm,
nominal 1.27 mm. The installed `Package_SO:SO-16_3.9x9.9mm_P1.27mm`
candidate has 1.75 × 0.60 mm pads at 1.27 mm pitch. Its courtyard extends
only 0.05 mm beyond the maximum body end before placement tolerance. The
unusually wide stated pitch range also warrants manufacturer clarification:
if interpreted as a cumulative row pitch limit, outer lead position could
fall outside the nominal-pitch pads. Obtain an order-specific drawing or land
recommendation and establish fit and assembly margin. Default official silk
is accepted. The footprint remains withheld and project fallback is disabled.
