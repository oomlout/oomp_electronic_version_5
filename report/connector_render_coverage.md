# Connector render coverage

556 exact connector IDs across 26 taxonomy families. The [per-part ledger](connector_render_coverage.json) records each construction, workflow, footprint, installed model candidates, local drawing and existing display assets.

An installed STEP is a candidate for inspection. A legacy image may already be a drawing-based studio render. Check its provenance and README before spending render time. Footprint board exports can include pads or a bare board. The studio count checks render metadata and page links.

| Catalogue family | IDs | Studio on page | Prepared | Legacy image | Footprint STEP | Research / repair |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| audio_jack | 1 | 0 | 0 | 0 | 0 | 1 |
| coin_cell_holder | 1 | 0 | 0 | 0 | 0 | 1 |
| dc_power_jack | 2 | 0 | 0 | 1 | 0 | 1 |
| easyc | 1 | 0 | 0 | 0 | 0 | 1 |
| gnss_header | 1 | 0 | 0 | 0 | 0 | 1 |
| header | 155 | 15 | 2 | 32 | 82 | 24 |
| header_long | 40 | 0 | 0 | 40 | 0 | 0 |
| header_oobb | 14 | 0 | 0 | 14 | 0 | 0 |
| housing_contact | 1 | 0 | 0 | 0 | 0 | 1 |
| ic_socket | 6 | 0 | 0 | 0 | 0 | 6 |
| idc_box_header | 4 | 0 | 0 | 0 | 0 | 4 |
| jst | 1 | 0 | 0 | 0 | 0 | 1 |
| jst_gh | 15 | 0 | 0 | 15 | 0 | 0 |
| jst_ph | 81 | 0 | 0 | 18 | 30 | 33 |
| jst_sh | 63 | 0 | 0 | 31 | 31 | 1 |
| jst_xh | 53 | 0 | 0 | 22 | 31 | 0 |
| jumper_shunt | 2 | 0 | 0 | 0 | 0 | 2 |
| micro_sd | 2 | 0 | 0 | 0 | 0 | 2 |
| micro_usb | 1 | 0 | 0 | 0 | 0 | 1 |
| rf_cable_assembly | 1 | 0 | 0 | 0 | 0 | 1 |
| sma | 1 | 0 | 0 | 0 | 0 | 1 |
| terminal_block | 97 | 1 | 0 | 0 | 27 | 69 |
| u_fl | 1 | 0 | 0 | 0 | 0 | 1 |
| usb_a | 6 | 0 | 0 | 0 | 0 | 6 |
| usb_c | 3 | 0 | 0 | 0 | 0 | 3 |
| xh | 3 | 0 | 0 | 0 | 0 | 3 |

## Construction checks

| Workflow | IDs | Check |
| --- | ---: | --- |
| GNSS header | 1 | Check the two-row mating arrangement, pitch, board spacing, gender and mounting before selecting a model. |
| IC socket | 6 | Verify socket style, cavity count, row spacing, pin-one notch and contact profile. A DIP IC body is a different article. |
| IDC box header | 4 | Check shroud, polarizing notch, pin one, row pitch and contact count against the exact IDC drawing. |
| JST board connector | 131 | Match exact series, suffix, circuits, latch, entry direction, through-hole/SMT and mounting tabs. Compare with the mating cable housing. |
| Micro USB | 1 | Check receptacle type, five signal contacts versus shield/mechanical pads, shell anchors and board seating. |
| OOBB header | 14 | Compare the project-specific retained and removed positions, row layout and orientation with the source model and assembly drawing. |
| RF cable assembly | 1 | Review both end fittings, genders, cable length and exit angles; a single board connector cannot represent an assembly. |
| RF coax | 2 | Check series, gender, centre contact, shield and edge/SMT launch. Compare the exact drawing and PCB reference plane. |
| USB A | 6 | Verify gender, receptacle orientation, number of ports/contact rows, tongue, shell tabs and mounting style. |
| USB C | 3 | Check populated contact count, tongue, shell stakes, entry orientation and top/mid mount; pin counts alone do not define shell geometry. |
| angled header | 80 | Verify bend, long/short mating length, row count and tails against the side view. A shared horizontal footprint leaves length open. |
| audio jack | 1 | Verify TRRS contact order/count, barrel diameter, opening direction, mount tabs and switching terminals. |
| board power jack | 1 | Verify plug dimensions, horizontal or vertical entry, switching contacts, mounting lugs and body outline. |
| cable housing | 86 | Use the unfitted cable-side body. Check cavities, plugged positions, latch, ears, key, pitch and colour. Review existing Harwin/JST drawing-based assets. |
| coin-cell holder | 1 | Check cell diameter, insertion direction, retaining spring and positive/negative contacts. Show the holder in the documented state. |
| crimp contact | 11 | Show one loose contact. Check socket versus pin, mating spring, both crimp wings, wire gauge and exact plating. Distinguish loose and carrier-strip views. |
| extended header | 40 | Measure the extended pin and tail lengths. The standard straight header is a comparison model only. |
| free-hanging terminal | 2 | Check plug versus socket, keying, wire entry, screw access and mating pitch. Leave out PCB tails on a cable-side terminal. |
| jumper shunt | 2 | Check pitch, open versus closed top and the conductive bridge joining two receptacles. |
| memory-card socket | 2 | Verify card orientation, entry, latch or friction fit, detect switch, shell and terminal arrangement. |
| panel power jack | 1 | Review the existing DC-022B front/rear studio images, keyed barrel, nut and terminals using the custom model provenance. |
| straight header | 65 | Check rows, pin count, female sockets versus pins, pitch, insulator and exposed lengths. Verify plating independently. |
| terminal block | 95 | Identify wire entry, screw access, pole count, pitch, body and fixed versus pluggable construction. Verify STEP availability and vendor geometry. |
