# 044 · USB 2.0 Type-C receptacle

Use the existing [HRO TYPE-C-31-M-12 drawing](../../../../parts_source/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12/datasheet.pdf) and [scene review](../../../../kicad_agents/component_records/DISPLAY_RENDER_USB_C_HRO_REVIEW.md) for the catalogue candidate. The drawing specifies 5 A and 20 V in section 4-1. The connector has 16 mating contacts and twelve signal lands. The project footprint name alone does not establish a purchase order.

| Feature | Six source references | HRO page 1 | SHOU HAN page 6 |
| --- | --- | --- | --- |
| Locators | 5.78 apart, Ø0.65 | 5.78 apart, Ø0.60 | 5.78 apart |
| Shell spacing across board | 8.64 | 8.65 | 8.65 |
| Shell spacing front to rear | 4.18 | 4.18 | 4.20 |
| Slot length rear / front | 1.70 / 1.20 in three originals | 1.70 / 1.40 | 1.60 / 1.30 |

All dimensions in mm. The [SHOU HAN drawing](../../../../parts_source/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073/datasheet.pdf) was compared first. HRO also matches the 4.80 and 6.40 mm shared power and ground land spans. Signal lands are 0.275 wide in the first source, compared with 0.30 in HRO. CC1 and CC2 are distinct. A6/B6 and A7/B7 are paired. Check shell bonding separately.

CP2102N Friend X2, Feather STM32F405 X6 and MicroLipo X2 have matching original hashes and 24 milling segments per package on Eagle layer 46. The other three originals were unavailable. Their pad centres alone cannot prove the slot cuts. Verify converted slots, finished front opening length, board edge setback and shell clearance before assigning any reference. Retain the existing schematic-only decision. The scene omits unidentified shell marks.
