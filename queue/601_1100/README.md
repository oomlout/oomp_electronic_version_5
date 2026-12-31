# Component intake, ranks 601–1100

**All 500 ranks reviewed.** The ledger contains 461 ranks with selected orders and 39 board references. The [latest review](../reference_review/996_1100.md) lists the new selections made from board references, reused components and outstanding evidence for ranks 996–1100. See the [earlier review](../reference_review/README.md) for the remaining interfaces. Check each placement’s assembly notes before fitting a candidate.

These 500 candidates follow [301–600](../301_600/README.md). The [original upload](oomp_601_1100_full.json) describes 1,132 placements on 585 boards. [References](references.csv) lists the source checks for each placement. [Progress](progress.csv) records decisions by rank. A pending entry has no approved order or board assignment.

Follow [ranked preparation](../../kicad_agents/RANKED_PREPARATION.md) one rank at a time. Use the source hashes, pin functions and land geometry for each placement. Review unresolved schematic references and assembly variants before substitution. Check earlier orders for reuse. Keep research holds in [research.json](research.json), separate from [prepared orders](orders.json).

Run from the electronics root. The intake command without a rank selects the lowest pending rank across the registered guides. For this queue, specify the batch when saving evidence and use the local launcher for checks.

```powershell
python -B -X utf8 -m kicad_agents.ranked_intake --batch 601_1100 --summary
python -B -X utf8 -m kicad_agents.ranked_intake 601 --pads
python -B -X utf8 -m kicad_agents.ranked_evidence --batch 601_1100 $rank pdf $download --order $order --listing $listing --url $pdfUrl
python -B -X utf8 -m kicad_agents.ranked_evidence --batch 601_1100 $rank attach $id
python -B -X utf8 queue/601_1100/run.py finish --part $rank $order
```

## Review multiple orders at one rank

Use this when the board evidence separates a generic row into exact variants. Rank 735 has two blue narrow-beam and two clear wide-beam emitters. Save the first order under the numeric rank and each additional order under a distinct lowercase suffix such as `735b`. For each order review its source, photos, placement list, exact definition and registered drawing adapter. Include every suffix in one dry run. The following command rechecks both orders for 735.

```powershell
python -B -X utf8 queue/601_1100/run.py finish --part 735 IR333-A --drawing-id electronic_led_5_mm_infrared_940nm_blue_everlight_ir333_a --variant b IR333C/H0/L10 electronic_led_5_mm_infrared_940nm_water_clear_everlight_ir333c_h0_l10
```

Repeat `--variant SUFFIX MPN DRAWING_ID` for further PDF-backed drawings at the same rank. Inspect every result before using `--record`. Listing-only and STEP drafts stay on the separate review path. Count board placements once per rank.

## Shared checks

The launcher uses the shared checks in 301_600 with a separate ledger, evidence folder and source indexes. Use `tmp/601_1100/<rank>/` for drafts. Review a dry check before adding `--record`. Use `run.py progress` to rebuild [local sources](local_sources.csv), [research sources](research_sources.csv) and progress. Rerun [the source audit](audit_sources.py) only with the sibling checkout available. It verifies the input hashes and checks for overlapping placements with both preceding queues.
