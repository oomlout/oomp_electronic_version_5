# HRO TYPE-C-31-M-12 USB-C connector

The source record identifies TYPE-C-31-M-12 and LCSC C165948. The HRO
manufacturer drawing is retained at
`parts_source/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12/datasheet.pdf`;
its title block identifies TYPE-C-31-M-12. Its contact table specifies A1/B12
and A12/B1 GND, A4/B9 and A9/B4 VBUS, A5 CC1, B5 CC2, A6/B6 D+, A7/B7 D-,
A8 SBU1 and B8 SBU2. The installed `Connector:USB_C_Receptacle_USB2.0_16P`
symbol has these 16 contact numbers and functions plus a separate SH shield
terminal. Only this symbol is independently approved; it is not bound to a
footprint. The four power/ground pairs share lands on the drawing: they must
be placed on the same respective nets when a footprint is eventually paired.
How the shell slots map to SH remains part of the footprint review.

HRO's recommended PCB layout includes 12 contact lands, two locating holes,
four shell slots and a specified board edge. The installed exact-name HRO
footprint's rear slots are 0.60 × 1.20 mm, versus the drawing's 0.60 × 1.40 mm
recommendation; its contact lands also differ in position and length. The
cross-vendor GCT USB4105 footprint more closely follows those land and slot
dimensions but its marked board edge and 3D model differ. Neither is approved.
Verify contact soldering, shell-to-SH mapping, paired land numbers, actual
finished slots, body and mating clearance and the board edge before release.
Default official silkscreen is acceptable, and a separate hand-solder
footprint is optional. Project fallback remains disabled.
