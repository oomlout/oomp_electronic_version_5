# SHOU HAN TYPE-C 16PIN 2MD(073) display-model review

Exact catalogue ID:
`electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073`.
The locally captured six-page PDF is `parts_source/<id>/datasheet.pdf`,
SHA-256 `d7402f97ab4b2e810374dce52f701fe336d5cdb34d390339ce33046613ad941c`;
page 6 contains the exact part's drawing. Poppler reported missing fonts, but
the dimensions and views discussed here were legible in the rendered page.

The drawing shows an 8.94 × 7.35 mm shell, 3.16 mm overall height, four shell
stakes, sixteen contact positions and a twelve-pad board layout. Its bottom view
shows 6.15 mm and 4.55 mm tail spans, paired outer contacts at 0.25 mm spacing,
and 0.50 mm pitch through the centre. The top view has paired retention
apertures and two separate groups of fine marks. It specifies stainless front
shell and mid-plate, copper-alloy contacts and gold-plated mating areas; plastic
colour is not stated. The dark tongue and exact rendered finishes are illustrative.

`display_model_usb_c_shou_han.py` is a separate procedural reconstruction based
on this drawing; it is not HRO or KiCad manufacturer CAD. It uses the reported
shell envelope, overall height, two groups of top marks and sixteen separate
rear tails. The outer envelope is about 8.94 × 7.695 × 3.16 mm including the
tail projection. Stake profiles, aperture depth, tongue, shell seams and fine
details are simplified or inferred. The 0.25 mm pair dimension is interpreted
as a centre spacing in this display draft and should be verified against an
authoritative model before any use beyond illustration. The drawing is the
authority for production; this is neither a footprint nor manufacturing CAD.

The source and working records now use the page 6 height of 3.16 mm in both
dimension fields. Other inherited HRO-specific connector dimensions were
removed. The drawing's twelve PCB lands pair four sets of named contacts; the
preview remains illustrative and is not a verified land pattern. Do not use a preview as a final:
review a model-specific preview, inspect the full render, run the guarded
publisher and inspect the exact generated catalogue page before declaring it
complete. `DISPLAY_RENDER_USB_C_16P_RESEARCH.md` documents the separate HRO
part and GCT comparison.
