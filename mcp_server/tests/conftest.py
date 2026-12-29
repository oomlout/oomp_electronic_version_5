import json

import pytest

from mcp_server.catalog import catalog


@pytest.fixture
def parts(tmp_path, monkeypatch):
    root = tmp_path / "parts"
    library = tmp_path / "kicad_libraries/OOMP_HandSolder.pretty"
    library.mkdir(parents=True)
    for part, code in (("chip_a", "AX"), ("chip_b", "BX")):
        (library / f"{part}.kicad_mod").write_text(f'(footprint "{part}")')
        folder = root / part
        folder.mkdir(parents=True)
        data = {"id": part, "md5_6_alpha_upper": code, "md5_6_alpha_legacy": "XX",
                "category": "mcu", "part_number_manufacturer": "PART-1",
                "kicad": {"symbol": "Device:Chip", "hand_solder": "Package:SOIC"},
                "oomlout_ai_roboclick_1": {"history": "DO NOT EXPOSE"}}
        if part == "chip_a":
            data.update(bip_39_3_word_space="one two three",
                        distributors=[{"part_number": "C123"}],
                        pins={"pin_10": {"name": "GND"}, "pin_2": {"name": "OUT"}})
        (folder / "working.yaml").write_text(json.dumps(data), encoding="utf8")
    monkeypatch.setenv("OOMP_PARTS_DIR", str(root))
    catalog.cache_clear()
    yield root
    catalog.cache_clear()
