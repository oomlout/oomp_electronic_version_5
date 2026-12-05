---
description: Add one ranked OOMP component through the single-file intake
argument-hint: <queue rank>
---

Add only rank $ARGUMENTS from `queue/recommended_parts_ranked.md` in this repository. If the rank is missing, ask for it.

1. Read `config/zcode_part_details/README.md` and the assigned row. Check for an existing part.
2. Find one same-family taxonomy example. Verify the exact part, PDF pages and package. Use DigiKey or Mouser first for ICs.
3. Send one complete YAML mapping to `python -B zcode_part_details.py add` on standard input. Use the folder path it prints.
4. Run the guide's exact read-only validation and report the path, sources, result and remaining unknowns. Stop there.
