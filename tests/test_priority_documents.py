import pytest

from action_check_priority_documents import inspect_pages, main


@pytest.mark.parametrize("text, expected", [
    ("FOJAN FJ-JS-3001 V2.0\nFRC 0201 0402 0603 0805 1206", True),
    ("FOJAN FJ-JS-3001 V1.0\nFRC 0201 0402 0603 0805 1206", False),
    ("FOJAN FJ-JS-3001 V2.0\nFRC 0402 0603 0805 1206", False),
    ("Samsung CL05A475KP5NRN 4.7 µF X5R 10 V ±10% 0402", True),
    ("Samsung CL05A475KP5NRNC 4.7uF X5R 10V ±20% 1005", False),
    ("Samsung CL05A475MP5NRNC 4.7uF X5R 10V ±20% 1005", False),
    ("LIS3DHTR LGA-16 Tape & Reel", True),
    ("LIS3DH LGA-16 Tape and reel", False),
    ("LIS3DHTR LGA-16 Tray", False),
])
def test_document_hints(text, expected):
    results = list(inspect_pages(["cover", text]))
    assert any(all(hits.values()) for _, hits in results) == expected
    if expected:
        assert all(numbers == [2] for numbers in results[0][1].values())


def test_mixed_batch_reports_bad_file_and_scans_next(tmp_path, capsys):
    pymupdf = pytest.importorskip("pymupdf")
    bad = tmp_path / "error.pdf"
    bad.write_bytes(b"<html>unavailable</html>")
    good = tmp_path / "document.pdf"
    with pymupdf.open() as document:
        document.new_page().insert_text((60, 60), "LIS3DHTR LGA-16 Tape and reel")
        document.save(good)
    assert main([str(bad), str(good)]) == 1
    output = capsys.readouterr().out
    assert "Unable to read" in output and "ST LIS3DHTR" in output
    assert main([str(good)]) == 0
