# Terra catalogue render backfill

Open the electronics checkout in Terra and paste the goal below.

```text
/goal Backfill catalogue parts missing 3D display renders with reviewed, appropriately marked renders. Show the tabletop pinout first where supported, followed by the OOMP millimetre measuring mat and studio close-up. Inspect the pinout and packed Blender scene following kicad_agents/PINOUT_RENDER.md. Skip parts that already have renders. Work through LEDs first, then diodes, then resume connectors, then finish the other outstanding catalogue families.

First audit recent backfill mat renders. Read kicad_agents/component_records/DISPLAY_RENDER_MAT_SCALE_INCIDENT_AUDIT.md for the measured examples. Start with parts that nearly fill the grid or approach the ruler or branding. Use the tight crop approved for small parts, including the DB107 and 2.54 mm right-angle headers. Show the entire package and enough labelled grid to judge its size. The mat edges may extend outside the view. Verify the scene's 1 mm grid on both axes and measure a feature against the visible ruler in the full-size PNG. For headers, check pin count, centre-to-centre pitch and housing length against independent dimensions. Record the evidence, camera field, cause, correction and review for each ID. Regenerate confirmed failures, inspect PNG and thumbnail, and verify the local catalogue main image. Preserve products that already had renders before backfill. Finish the retrospective before resuming the normal queue.

Work locally in C:\gh\oomp_electronic_version_5. Read kicad_agents/DISPLAY_RENDER_BACKLOG_AGENT.md and DISPLAY_RENDER_AGENT.md in the same directory. Follow the current catalogue goal and mat delivery check in kicad_agents/DISPLAY_RENDER_TERRA_RUNBOOK.md. The resistor pilot illustrates the review process. Use batches of up to five exact IDs and continue automatically between batches.

Refresh the backlog with normal repository Python:
python -m kicad_agents.display_render_inventory --output tmp/display_render/terra_backfill/inventory.json
python -m kicad_agents.display_render_probe --output tmp/display_render/terra_backfill/probe.json

Use the inventory across all categories. The probe adds footprint and STEP leads for six categories. Skip parts with existing renders. Add the mat to newly created backfill renders and new intake parts. Keep a resumable ledger with exact IDs, studio status, mat status, pinout status, page checks, evidence and holds. If intake owns an ID, defer it and recheck before closing that category.

Within each category group by physical package and referenced STEP. Check one representative body's geometry against the drawing, then check the dimensions, leads, orientation and visible appearance for each variant. For LEDs check the unpowered lens, tint, construction and polarity features. For diodes check the cathode band, printed code and terminal markings where applicable. Trace markings to the represented manufacturer and part. Keep an evidenced blank package blank. Reuse a finished image only for a verified identical visual recipe. If the model is missing, source it or build a dimensioned display adapter from the drawing and record provenance.

Run the exact queue and adapter or the documented composite/reuse route. Use tmp/display_render_env/Scripts/python.exe for studio rendering and OOMP_RENDER_BACKEND=auto_cuda. Inspect the preview and final, validate and install the reviewed studio bundle, then follow the runbook's mat delivery check. Lay radial LEDs on their sides on the mat. Inspect the full mat image and thumbnail for scale, framing, body, leads, polarity and markings. Verify the generated README and web.yaml show the pinout, mat and studio views in that order. Lead with the mat where the pinout is unavailable.

Reconcile every ID in the current category before advancing. Record any genuine hold with the exact missing evidence or reproducible tool failure, try recoverable fixes, and continue with the other parts. Report delivered and held IDs separately. Resume connectors only after the LED and diode passes. Preserve unrelated work and keep publication local to the selected catalogue pages.
```
