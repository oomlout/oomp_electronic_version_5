# Preparing ranked project parts

Follow [ingestion tools](INGESTION_TOOLS.md) to import the next full JSON, claim parallel research, find local PDFs, prepare a family draft and check drawing inputs. One coordinator records reviewed decisions. For assigned ranks append `--worker NAME` to the final recording command after submission.

Prepare the inputs for [automatic engineering drawings](ENGINEERING_DRAWINGS.md) without running the drawing action. Use physical length, width and known height in `dimensions_mm`, complete pin numbers and names, and verified KiCad selections. Put estimates, package limits and the mounting face in `drawing_handoff`. Leave unavailable measurements absent. The new views do not require `diagram_evidence`.

Use this path when the assignment asks for catalogue and display preparation without renders. Work from the electronics repository root in UTF-8 PowerShell. Use one writer. Leave the project checkout, publication, library packaging and image generation alone. A prepared scene is a candidate for later rendering. Board substitution and visual approval require separate reviews.

[Batch ledger](../queue/301_600/progress.csv) · [Definition schema](../config/zcode_part_details/README.md) · [Checks and recovery](../queue/301_600/README.md) · [Drawing inspection](CAD_RESEARCH.md)

## Start or resume

See the [board reference reviews](../queue/reference_review/README.md) for unresolved interfaces. A `catalogue reference` has a local definition and an approximate display model. Its source board measurements, rejected alternatives and unresolved questions stay in `research.json` and the evidence folder. The per-batch `board_parts.json` maps catalogue IDs to designators. These rows count separately from prepared orders and retain their assembly holds. Use `--pads` for the per-board electrical connections. Never put an inferred manufacturer code into the order ledger.

When exact evidence arrives, keep the original review under the rank's evidence folder. Remove that rank from both `board_parts.json` and `research.json` together, rebuild progress, then follow the usual order checks and recording steps. Keep the reference definition available for old links. Confirm the new placement coverage against the review, particularly for multi-colour and stacked assemblies.

Start with the combined summary. It discovers each `queue/<batch>/oomp*full.json` with its progress and placement ledgers. The reader checks for repeated ranks and repeated board/designator pairs across queues before picking the lowest pending rank. If registration is incomplete, repair the named ledger before resuming. Keep unrelated uploads outside these ranked folders.

Use `--batch 601_1100` to inspect one batch in isolation. This skips cross-batch comparisons. Queues created by `kicad_agents.ranked_batch` include a launcher and a checksum of the original upload.

```powershell
python -B -X utf8 -m kicad_agents.ranked_intake --summary
python -B -X utf8 -m kicad_agents.ranked_intake
```

The second command picks the first pending rank. A rank on research hold keeps its place. Supply a rank to reopen it. The tool checks each board and reference against the saved intake and placement audit. It reads the previous checks, so a changed project checkout still needs its own source audit. The brief includes the batch name. A null `next_pending` means the queue has no untouched requests. Look separately at research, board references and publication. You can still use `--match` or `--step` when every rank has a decision.

```powershell
python -B -X utf8 -m kicad_agents.ranked_intake 565 --pads --match PDS560-13
python -B -X utf8 -m kicad_agents.ranked_intake 566 --match SHT3
python -B -X utf8 -m kicad_agents.ranked_intake 564 --step SOIC-8_3.9x4.9mm_P1.27mm.step
```

- Start with the compact view. Use `--pads` for individual pads, rotations, drills and nets across all sites. Large ranks can have hundreds of placements. Pipe JSON to `ConvertFrom-Json` and select only the sites you need. Layout groups summarize the earlier audit. Check rotations, paste, orientation, net functions and board revisions independently.
- Search exact order first. Repeat `--match` with a family or supplier code for additional leads. The search covers recipe orders, catalogue folder names, Downloads PDF filenames and matching ranked capture records. Results are bounded. Also check family population files and local sources for aliases, generic values and opaque filenames. A matching package, similar string or distributor number alone cannot establish identity.
- Review saved evidence and `tmp/<batch>/<reference>/` before opening a browser. The stage can survive a chat restart but Git ignores it. If an exact definition already exists, work from its owning source. Keep the previous order, revision and rejected evidence intact.
- Treat `identity unchecked` as a missing comparison and `identity review` as a discrepancy to investigate. Check the original XML before assuming a converted symbol name is correct. At 565 the two anode lands share one electrical terminal. Both must be connected. Set comparisons of pin numbers alone cannot catch a missing duplicate land.

## Save local evidence

Use the in-app browser for this queue. Follow the observed link to the document. Some distributor PDF links lead to an HTML viewer. Save the actual PDF through the browser and retain the listing and document URLs separately. A visible tab alone does not establish that bytes were saved. Use local files only with the importer below. It performs no requests. Supply accurate origin details.

For a GitHub document page such as rank 795, use the in-app browser’s **Download raw file** button. With browser automation, start the download listener before clicking the button. Inspect the current page for the exact accessible name first.

```js
await Promise.all([
  page.playwright.waitForEvent("download", {timeout: 20000}),
  page.playwright.getByRole("button", {name: "Download raw file", exact: true}).click()
])
```

Check Downloads for the actual PDF, including any numbered copy. Verify the order on the title page and the complete page count before import. Preserve the GitHub document URL used for the download and the product listing separately. A screenshot of the preview can support a review but cannot replace the original file. The importer can verify bytes and format but cannot independently attest which application downloaded a file.

If tab export or the browser asset bundle times out, return to the manufacturer's visible document list. Identify the exact datasheet row and its single PDF link. In the in-app browser, use the link locator's `downloadMedia({timeout: 120000})` and keep its returned path and the link's full URL. For rank 580 the MCP4728 Data Sheet row saved DS22187E this way. Check Downloads before retrying. Validate the local PDF, page count, document number and order before importing. A viewer URL, an HTML response or an empty download is insufficient.

Set `$batch` to the batch name from the brief. Set `$rank`, `$order`, `$listing`, `$pdfUrl` and `$download` from the assignment and observed browser result. Use the physical PDF page index starting at 1. The tools need PyMuPDF, PyYAML and Pillow. For ranks 1–99 use the three-digit evidence reference.

```powershell
python -B -X utf8 -m kicad_agents.ranked_evidence --batch $batch $rank pdf $download --order $order --listing $listing --url $pdfUrl
if ($LASTEXITCODE) { throw 'Check the downloaded document' }
$sheet = "tmp/$batch/$rank/datsheet.pdf"
python -B -X utf8 -m kicad_agents.cad_research inspect $sheet --find marking --find ordering
```

Inspect the actual pages, including scanned drawings. For a previously captured family PDF, inspect the exact order, package and revision first. Replace `--url $pdfUrl` with `--reuse $priorCaptureJson` and supply the existing local PDF as `$download`. This retains the original acquisition details and checks its hash and page count. The new listing must support the selected order. Example 566 reuses the Sensirion family PDF from [162](../queue/next_300/evidence/162/datasheet.json).

For earlier project candidates, `--reuse` also accepts the original `config/zcode_part_details/<id>/research/capture.yaml`. The importer checks the local PDF against that receipt and reads the page count from the matching file if the receipt omitted it. Keep the original acquisition method and date.

Capture original photos with the browser where possible. The photo command writes to the queue evidence folder. Use a distinct role for a conflicting board image. Add `--screenshot` only for a screenshot and give the page URL in that case.

```powershell
python -B -X utf8 -m kicad_agents.ranked_evidence --batch $batch $rank photo $imageFile --url $imageUrl --role photo
python -B -X utf8 -m kicad_agents.ranked_evidence --batch $batch $rank photo $boardPhoto --url $boardUrl --role reference
```

### 4UCON member drawings

Search the exact five-digit number in the signed-in in-app browser. Allow slow pages to settle. Check the final URL and result row after navigation, including the contact count, switches and post option. Save the listing description without account details. Open the row's drawing and save the PDF from the loaded viewer assets. A download timeout may leave an incomplete file in Downloads.

For discontinued items, record a zero-match search as such. At [712](../queue/601_1100/evidence/712/manufacturer.json) the old drawing link returned no file. The manufacturer's archive still served [19646.pdf](http://www.4uconnector.com/online/object/4udrawing/19646.pdf) under the same five-digit filename convention as the current catalogue. Read every title block and check the revision, dimensions and circuit. A similar current listing can be a different item. Keep it as rejected evidence with its own metadata.

The legacy site served these drawings over HTTP. Keep the actual URLs and never store credentials or session identifiers. The offline importer accepts only the four reviewed HTTP listing and drawing pairs with their exact SHA-256 values. A matching hash checks that the saved bytes remain unchanged. It cannot authenticate the original server. Leave the general HTTPS requirement in place.

## Define and check one exact order

Follow the single-file schema. Include the full manufacturer order code, package-last IC taxonomy, electrical limits, pins, KiCad selections, dimensions and drawing handoff. Record physical page numbers, assembly risks and evidence limitations. If the board and photo disagree, name both and put an explicit hold in the assembly field. At [563](../queue/301_600/evidence/563/) the chip photo omits the C suffix. At [564](../queue/301_600/evidence/564/) the photo shows the other package. Neither discrepancy can be settled by a successful CAD check.

Use the create-only `zcode_part_details.py add` command for a new definition. With the printed ID in `$id`, attach the inspected drawing. It checks the order and both URLs before copying the catalogue's deliberately spelled `datsheet.pdf` and the queue's `datasheet.json`. A retry accepts identical bytes and refuses replacements. If an evidence file differs, inspect it and reconcile the records separately.

```powershell
python -B -X utf8 -m kicad_agents.ranked_evidence --batch $batch $rank attach $id
if ($LASTEXITCODE) { throw 'Check the capture and definition' }
python -B -X utf8 action_generate.py --exact --check --filter $id
if ($LASTEXITCODE) { throw 'Fix the exact definition before proceeding' }
```

## Reuse reviewed geometry

For SMD aluminum electrolytics such as rank 605 use the reviewed SHA-256 of the exact `Capacitor_SMD:CP_Elec_<diameter>x<height>` STEP. Supply native bounds in millimetres across terminals, base width and full height. Check both pad positions and the dark sector on the model. Pad 1 is positive. Rotate the marking with the negative sector, omit lot codes and review the photo against the exact voltage and series. The scene check requires one flat metal top face. Leave voltage margin, polarity or ripple concerns in the assembly review.

For axial resistors, rank 658 covers Yageo CFR-25JB-52 integer R, K or M orders only. Check the exact order, 5% tolerance, 0.25 W rating and 10.16 mm board pitch. Use the matching DIN0207 horizontal STEP with its reviewed SHA-256 and formed bounds `[10.76, 2.5, 5.5]`. Use Yageo CFR V.3 page 14 and supply `verified_literal` with the four band names separated by ` / `. The checker derives digits, multiplier and gold tolerance from the definition and checks the 6.3 mm body span on the model. Keep the coating shade illustrative. Check different series, pitches, lead forming and tolerances separately.

For tactile switches, use a reviewed switch template only with its matching KiCad footprint and STEP. Rank 759 also supports first use of the exact B3S-1000 STEP with its reviewed SHA-256 and native dimensions. The Omron top view groups terminals 4/3 as KiCad contact 1 and 2/1 as contact 2. Keep the ivory plunger, the two metal colours and the dark base separate. Supply native `bounds_mm` in the order `overall_length` across terminals, body `width`, then total `height`. Check the contact pairs by physical position across the board, manufacturer drawing and KiCad pads. Use `unmarked_illustration` with empty text only after reviewing the target's own evidence. Rank 601 uses KMR221 geometry for KMR231. These differ in force. Keep the 2.5 mm board variants on assembly hold even though the pad geometry agrees.

For simple ICs with a standard KiCad STEP, use [the SO8 example](../queue/301_600/example_so8.yaml). This replay is read-only.

```powershell
python -B -X utf8 queue/301_600/finish.py --part 564 'PCT2075D,118' --step-draft queue/301_600/example_so8.yaml
```

For a new entry, copy the example to `tmp/<batch>/<rank>/step.yaml`. Replace every field. Use an existing reviewed template ID and independently verify its STEP path, pin count, pitch, lead form, index and package drawing. Check the model bounds in millimetres along X, Y and Z. For the supported upright SO packages these are span across leads, body length and height. The tool discards template scale and marking. Only a documented height adjustment is supported. Use the manual path for custom adapters, auxiliary marking regions, rotated models, special finishes and unusual lead geometry.

Enter fixed lettering only, quoted as text. Record the evidence rule in the part definition and the physical page in the draft. Specify measured placement and rotation relative to pin one. Exclude dates, serials, tracking and lot characters. For an illustration with no text use `marking: {policy: unmarked_illustration, text: ""}` and explain the evidence or uncertainty. Blank artwork does not prove a physically unmarked package.

```powershell
$draft = "tmp/$batch/$rank/step.yaml"
switch ($batch) {
    '301_600'  { python -B -X utf8 queue/301_600/finish.py --part $rank $order --step-draft $draft }
    '601_1100' { python -B -X utf8 queue/601_1100/run.py finish --part $rank $order --step-draft $draft }
    default    {
        if (!(Test-Path "queue/$batch/ranked_batch.json")) { throw "Check the registration instructions for $batch" }
        python -B -X utf8 "queue/$batch/run.py" finish --part $rank $order --step-draft $draft
    }
}
if ($LASTEXITCODE) { throw 'Resolve the dry check before recording' }
```

Inspect the result and original evidence. When satisfied, run the same command with `--record`. It checks the proposed recipe in isolation before adding it to the registry, recording the rank and refreshing the indexes. An interrupted write can leave a valid recipe ahead of the ledger. Rerun the same draft unchanged. Conflicting recipes stop the operation. The preview checks selected evidence only. Recording checks the full evidence indexes.

When a different rank calls for the same exact order and recipe, reuse both. Import the verified PDF with `--reuse` and inspect the board sites independently. If the definition describes earlier boards, put this review in `queue/<batch>/evidence/<rank>/placement.json` before the dry run. Use rank 610 as an example. Supply exactly four nonempty strings named `rank`, `catalogue_id`, `board_evidence` and `assembly`. Both the dry run and progress table use the local notes. The shared marking and original board review stay intact. Document any substitution limits, including polarity, pad layout and minimum ratings.

For 0402 / 1005 metric MLCCs, see ranks 751–753. Verify the exact suffix, dielectric, rated voltage, nominal thickness, finish and marking evidence from the correct voltage range. Only reuse `electronic_capacitor_0402_100_pico_farad` with `Device:C`, two passive terminals, `polarized: false`, `Capacitor_SMD:C_0402_1005Metric`, `Capacitor_SMD.3dshapes/C_0402_1005Metric.step` and unscaled bounds `[1.0, 0.5, 0.5]`. Use `{policy: unmarked_illustration, text: ""}` and distinguish an explicitly unmarked order from a generic picture in the handoff. Check local pad rotation and inspect the original schematic for assembly variants. A site may be excluded from Production even when its board value and order match, as with C2 at rank 751.

For onsemi MM3Z in SOD-323, see rank 749. Compare the exact ordering row on page 3 of MM3Z2V4T1/D Rev. 15, the band and Pb-free dot on page 1 and the case 477 lands on page 7. Use the rank 308 template only with matching polarity, dimensions and lands. The rank 749 draft uses bounds `[2.5, 1.25, 0.9]` and marking `{policy: verified_literal, text: "0N\n."}`. The first character is zero. The second line locates the dot. Add another row to `mm3z_recipe` only after checking its order, marking and electrical limits individually.

For an enhancement-mode SOT-23 MOSFET with G, S, D on pins 1, 2, 3 respectively, follow rank 642. Check P or N channel against the KiCad symbol. Choose a reviewed MOSFET template using `Package_TO_SOT_SMD:SOT-23`. This STEP has 2.50 mm span and 3.00 mm length. Use it when those are the drawing maxima. Set the Z bound to the stated package height and keep nominal dimensions separately. When the code reads upright with the pair of legs below, use 270° for the text on the native STEP with the pair on the left. Exclude date and lot fields.

For radial electrolytics with 2.50 mm lead pitch, use a reviewed template of the same diameter. For 5 mm bodies follow rank 637 with the rank 312 template and `Capacitor_THT:CP_Radial_D5.0mm_P2.50mm`. For 6.3 mm bodies follow rank 664 with the KM106M100E11RR0VH2FP0 template and `Capacitor_THT:CP_Radial_D6.3mm_P2.50mm`. Use the corresponding STEP. For 10 mm bodies on 5.00 mm centres follow rank 790 with the `electronic_capacitor_10_mm_diameter_20_mm_tall_electrolytic_2200_micro_farad_16_volt` template and `Capacitor_THT:CP_Radial_D10.0mm_P5.00mm`. The minimum body height equals the diameter for each supported size. Check the sleeve centre at half the lead pitch from pad 1. Verify the order suffix for formed leads. Supply the body height in `dimensions_mm.height` and include 2 mm of clipped leads in the draft Z bound. Only the straight sleeve is lengthened. Use `illustrative_literal` for nominal value and voltage, with width and height limits for the curved text. Check the negative stripe against pad 2. A generic product photo cannot verify the exact sleeve printing.

For moulded tantalum capacitors, use rank 608 as a template example. Check positive stripe direction against pad 1, case code and metric dimensions, voltage code, height and the exact land pattern before reusing the model.

For the first use of a standard KiCad IC model, replace the `template` field with `reviewed_step_sha256`. Use the lowercase SHA-256 of the installed STEP after checking the model against the drawing. The library and model stem must match the selected footprint exactly. Confirm the KiCad header, licence, three material regions (body, terminals and index), pin-one corner and measured XYZ bounds. The dry run checks the file digest and loads the geometry. Rank 579 uses the native height. If only the installed model height differs, record the measured height in `native_height_mm`, specify the drawing height in `bounds_mm` and the definition, and explain the display adjustment. Rank 581 shows this with an older StepUp file. Check the licence in each file individually.

For a reviewed custom drawing with its own registered studio adapter, pass `--drawing-id <exact catalogue ID>` in place of `--step-draft`. Check the adapter and its geometry in the dry run before recording. Never combine the two options.

For already registered recipes omit `--step-draft`. Repeat `--part` to check several completed definitions in one serial process. Keep split orders, reused legacy definitions, research holds and listing-only exceptions on the [manual review path](../queue/301_600/README.md). No automatic board assignments, image approvals or promotions out of research holds.

### When a vendor publishes a diagram as an image

Use the manual review path for a single exact order. See [Adafruit 2765](../queue/601_1100/evidence/620/listing.json). Save the product listing and its linked drawing with the in-app browser as separate captures. Use the photo importer with roles `product` and `pinout` and the respective URLs. Inspect the actual saved pixels. If a full-page capture of a standalone image is blank, recapture the visible viewport. The importer rejects nearly uniform screenshots. Retain the photos and cite the diagram in `datasheet_note`. Keep the PDF URL absent, the page null and any missing mechanical details explicit. Check all pad coordinates and holes against the source boards. Record assumptions and any fit hold in the handoff.

After reviewing a custom drawing with the listing studio adapter, pass `--reviewed-listing` together with `--drawing-id` on both the dry check and the recording. This requires a matching `listing.json`, the local listing and diagram JPEGs and their capture metadata. It applies only to a plain top with no literal marking. The normal PDF checks apply when this flag is absent.

## Verify the handoff

Run these from the electronics root. They print JSON and do not write reports, generate images or update Git. Use the fast first command at a handoff. Use the second after registration or a build. The final example lists the first five IDs and their ranks from a reported group.

```powershell
python -B -X utf8 -m kicad_agents.ranked_status
python -B -X utf8 -m kicad_agents.ranked_status --evidence --publication
python -B -X utf8 -m kicad_agents.ranked_status --publication --show a4_review --limit 5
```

Count a placement once per board and designator. A rank can cover multiple variants, and several ranks can reuse one part. Report rank counts, placements and distinct catalogue IDs separately. Groups can overlap. A successful command means the audit ran. Read its groups before declaring the work complete.

| Finding | What to do |
| --- | --- |
| `reused_id` | Keep one part and the separate placement reviews. |
| `same_order_multiple_ids` | Compare maker, full suffix, package and finish before adding another part. Equal codes alone do not justify a merge. |
| `board_reference` | Keep the assembly hold. Never fill a missing order or footprint from a visual match. |
| `listing_only` | Check the saved listing, photographs and limitations. The recorded hash covers the definition. A PDF is not expected. |
| `missing_source`, `source_hash_changed`, `missing_receipt`, `receipt_review` | Reconcile the local evidence, order and physical page before reuse. Preserve the old receipt. The original next_300 queue uses its own receipt conventions and [source checks](../queue/next_300/check_sources.py). |
| `pdf_not_published` | Check the queue evidence, source owner and reviewed shared sheet before downloading anything. A saved PDF may still be absent from the generated page. |
| `not_built`, missing files or `a4_review` | Check the source dimensions and drawing manifest gaps. Only rebuild affected parts when authorised. Missing dimensions may be deliberate. |
| `navigation_missing`, `package_missing` or missing packaged CAD | Wait for the active build to finish its shared stages. Rerun the check before scheduling a single refresh. Do not start another full build during ingestion. |

The publication check compares local outputs, navigation links and KiCad manifest membership. It skips renders. It cannot establish image quality, mechanical fit, board compatibility, GitHub publication or the freshness of files already present.

## What to report

Give rank, order, exact ID, local evidence paths, CAD and scalar check results, fixed lettering and any holds. Run the summary again. If pausing with a draft, give the rank, staged filenames and the next concrete check. Keep local source coverage, catalogue preparation, assembly approval and rendered images separate.
