# Square drawings for the website

A new electronic component recipe runs `kicad_agents/square_action.py` after CAD and engineering drawings, before README and web publication. Both make-all modes include it. Rebuild one already populated part from the repository root with Inkscape available.

```powershell
python -B kicad_agents/square_action.py --part electronic_resistor_0603_10000_ohm
python -B -m pytest -q tests/test_square_drawings.py
```

The direct command refreshes images and their local record only. Normal generation also writes the website index. In `parts/<id>/web.yaml`, read `square_views` by key, then select `preview`, `svg` or `png`. Each path is relative to the component folder. Fall back to detailed views for missing keys and older records.

| Key | Files in the component folder | How to extend |
| --- | --- | --- |
| pins | `data/working_svg_square_pins.*` | Use `pins.py` for physical top views. Check pad numbers against the pin schedule and symbol before adding names. Keep unpaired copper numbered only. |
| dimensions | `data/working_svg_square_dimensions.*` | Use `dimensions.py` with the existing measured profiles. Preserve limits. REF indicates catalogue reference dimensions. Never infer body dimensions from copper. |
| schematic | `data/working_svg_square_schematic.*` | Use `schematic.py` for electrical symbols. Preserve polarity, active-low bars, unit count and signal order. Complex units can reuse local KiCad vector artwork. |

Each view has a 1200 px SVG and PNG, plus a 300 px PNG with the suffix `_300.png`. Keep the white background, the small `oom.lt/` link with six uppercase MD5 Alpha characters, and generous margins. Check actual 300 px previews next to one another. Preserve the full engineering and A4 files.

The local `data/square_manifest.json` records published views, missing evidence and hashes. SVG changes invalidate just that view. Increment `RASTER_VERSION` in the action for raster-only changes. Missing or changed outputs are repaired on the next build. A new hold retires only unchanged generated files. Never put manually authored originals in these output slots.

For a new family, start with a simple part and a dense one. Check pin 1 and the physical orientation against the footprint, compare pin names against the symbol, verify the dimension witnesses and confirm the thumbnail has no clipped text. Repeat the build to check file reuse.
