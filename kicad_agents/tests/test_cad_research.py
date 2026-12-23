"""Local and browser evidence tests with disposable sources and no network."""
from contextlib import contextmanager
from pathlib import Path
import shutil

import pytest
import yaml

from kicad_agents import browser_research_agent as browser, cad_research as research

URL = 'https://example.org/drawing.pdf'


def test_batch_is_snapshot_but_inventory_uses_live_status(tmp_path):
    queue = tmp_path / 'queue'
    queue.mkdir()
    (queue / 'terra_cad_review.csv').write_text('id,status\na,complete\nb,blocked\nc,blocked\n')
    (queue / 'terra_cad_blocker_batches.csv').write_text('batch,id,next_action\nB1,a,inspect\nB1,b,check\n')
    assert [(r['id'], r['status']) for r, _ in research.select(tmp_path, 'b1', None)] == [
        ('a', 'complete'), ('b', 'blocked')]
    assert [(r['id'], action) for r, action in research.select(tmp_path, None, None, True)] == [
        ('b', 'check'), ('c', '')]
    with pytest.raises(ValueError, match='Unknown blocker batch'):
        list(research.select(tmp_path, 'B9', None))


@pytest.fixture
def drawing(tmp_path):
    pdf = pytest.importorskip('pymupdf')
    path = tmp_path / 'Downloads' / 'ti_tps62000.pdf'
    path.parent.mkdir()
    with pdf.open() as d:
        d.new_page().insert_text((40, 40), 'TPS62000 family')
        d.new_page().insert_text((40, 40), 'Land pattern')
        d.new_page()
        d.save(path)
    return path


def test_local_sources_deduplicate_copies_and_report_issues(drawing, tmp_path):
    duplicate = tmp_path / 'tmp/terra_cad/sheets/j123.pdf'
    duplicate.parent.mkdir(parents=True)
    shutil.copyfile(drawing, duplicate)
    row = dict(id='electronic_example', mpn='TPS62000DGSR', manufacturer='TI', lcsc='C9999',
               part='IC TPS62000DGSR', status='blocked', product_url='', datasheet_url=URL,
               result_evidence='See tmp/terra_cad/sheets/j123.pdf p2.', local_pdf='missing.pdf')
    result, = research.find(tmp_path, [(row, 'verify lands')], drawing.parent)
    candidate, = result['candidates']
    assert candidate['pages'] == 3
    assert {copy['reason'] for copy in candidate['copies']} == {'review citation', 'name match'}
    assert result['issues'][0]['path'] == 'missing.pdf'
    assert result['status'] == 'blocked' and not (tmp_path / 'parts_source').exists()


def test_find_does_not_infer_equivalence_from_generic_prefix(drawing, tmp_path):
    row = dict(id='electronic_transistor_sot_23', mpn='', lcsc='', part='PNP',
               result_evidence='', local_pdf='')
    index = [(drawing, 'electronictransistorsot23differentpart')]
    assert not research.candidates(row, tmp_path, index, [])
    assert research.candidates(row, tmp_path, index, ['DifferentPart'])


def test_search_page_text_opaque_filenames_and_cache(drawing, tmp_path):
    source = tmp_path / 'tmp/terra_cad/sheets'
    source.mkdir(parents=True)
    assert not research.search_text(tmp_path, ['TPS62000'])['matches']
    shutil.copyfile(drawing, source / 'abc.pdf')
    shutil.copyfile(drawing, source / 'def.pdf')
    (source / 'broken.pdf').write_bytes(b'%PDF-')
    for _ in range(2):
        result = research.search_text(tmp_path, ['TPS-62000', 'land pattern', 'unrelated'])
        assert result['unique_pdfs'] == 1 and len(result['issues']) == 1
        hit, = result['matches']
        assert hit['hits'] == {'TPS-62000': [1], 'land pattern': [2]}
        assert len(hit['copies']) == 2


def test_page_numbers_search_and_images(drawing, tmp_path):
    output = tmp_path / 'images'
    result = research.inspect_pages(drawing, ['LAND pattern'], [2, 2], output)
    assert result['hits'] == {'LAND pattern': [2]} and result['no_text_pages'] == [3]
    image, = result['rendered_pages']
    assert Path(image).read_bytes().startswith(b'\x89PNG')
    with pytest.raises(ValueError, match='physical'):
        research.inspect_pages(drawing, [], [0], output)
    with pytest.raises(ValueError, match='physical'):
        research.inspect_pages(drawing, [], [4], output)


@pytest.mark.parametrize('content', [b'<html>Access denied', b'%PDF-1.7\npartial'])
def test_reject_invalid_download_before_writing(content, tmp_path):
    path = tmp_path / 'bad.pdf'
    path.write_bytes(content)
    with pytest.raises(ValueError):
        browser.import_browser_datasheet('part', path, URL, tmp_path / 'source')
    assert not (tmp_path / 'source').exists()


def test_stage_review_import_and_provenance(drawing, monkeypatch, tmp_path):
    @contextmanager
    def downloaded(url):
        assert url == URL
        yield drawing

    monkeypatch.setattr(browser, '_chrome_pdf', downloaded)
    source = tmp_path / 'source'
    staged = browser.stage_chrome_datasheet(URL, tmp_path / 'cache')
    info = research.describe_pdf(staged)
    assert info['source_url'] == URL and not source.exists()
    assert browser.stage_chrome_datasheet(URL, tmp_path / 'cache') == staged
    with pytest.raises(ValueError, match='URL or hash'):
        browser.import_browser_datasheet('part', staged, URL + '?other', source)
    with pytest.raises(ValueError, match='changed'):
        browser.import_browser_datasheet('part', staged, URL, source, expected_sha256='bad')
    assert not source.exists()
    path = browser.import_browser_datasheet('part', staged, URL, source, expected_sha256=info['sha256'])
    record = path.with_name('datasheet_source.yaml')
    original = record.read_bytes()
    provenance = yaml.safe_load(original)
    assert provenance['original_filename'] == drawing.name
    assert provenance['page_count'] == 3 and provenance['captured_utc']
    assert provenance['acquisition_method'] == 'chrome_browser_download'
    assert browser.import_browser_datasheet('part', drawing, URL, source) == path
    assert record.read_bytes() == original
    with pytest.raises(ValueError, match='provenance'):
        browser.import_browser_datasheet('part', drawing, URL + '?new', source)
    assert record.read_bytes() == original
    with pytest.raises(ValueError):
        browser.stage_chrome_datasheet('file:///local/drawing.pdf', tmp_path)
    with pytest.raises(ValueError):
        browser.import_browser_datasheet('../escape', drawing, URL, source)
    record.write_text('sha256: different\n')
    with pytest.raises(ValueError, match='hash mismatch'):
        research.describe_pdf(path)


def test_distinct_revision_cannot_silently_replace(drawing, tmp_path):
    source = tmp_path / 'source'
    saved = browser.import_browser_datasheet('part', drawing, URL, source)
    original = saved.read_bytes()
    drawing.write_bytes(original + b'\n')
    with pytest.raises(FileExistsError):
        browser.import_browser_datasheet('part', drawing, URL, source)
    assert saved.read_bytes() == original
