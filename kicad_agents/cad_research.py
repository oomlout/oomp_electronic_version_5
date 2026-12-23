"""Local CAD evidence search and page inspection. No network or catalogue writes."""
import argparse
import csv
import gzip
import json
from pathlib import Path
import re

import yaml

from kicad_agents.browser_research_agent import _sha256, open_drawing

ROOT = Path(__file__).resolve().parents[1]


def read_rows(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def select(root, batch, part_id, all_blocked=False):
    rows = {r['id']: r for r in read_rows(root / 'queue/terra_cad_review.csv')}
    if all_blocked:
        actions = {r['id']: r['next_action'] for r in read_rows(root / 'queue/terra_cad_blocker_batches.csv')}
        selected = [(key, actions.get(key, '')) for key, row in rows.items() if row['status'] == 'blocked']
    elif batch:
        entries = read_rows(root / 'queue/terra_cad_blocker_batches.csv')
        selected = [(r['id'], r['next_action']) for r in entries if r['batch'] == batch.upper()]
        if not selected:
            raise ValueError('Unknown blocker batch')
    else:
        selected = [(part_id, '')]
    for key, action in selected:
        if not re.fullmatch('[a-z0-9_]+', key) or key not in rows:
            raise ValueError(f'Unknown CAD review ID {key}')
        yield rows[key], action


def normalize(value):
    return re.sub('[^a-z0-9]', '', value.lower())


def index_pdfs(root, downloads, extra_dirs):
    """List names once per batch. Read bytes only for plausible candidates."""
    folders = [(downloads, False), (root / 'source_file', False),
               (root / 'source_file/datasheets', True), (root / 'parts_source', True),
               (root / 'tmp/terra_cad/sheets', True), (root / 'tmp/cad_research', True)]
    folders.extend((p, True) for p in extra_dirs)
    for directory, recurse in folders:
        if directory is None or not directory.is_dir():
            continue
        for path in directory.glob('**/*.[pP][dD][fF]' if recurse else '*.[pP][dD][fF]'):
            if path.is_file():
                name = path.parent.name if path.name.lower() == 'datasheet.pdf' else path.stem
                if path.with_suffix('.capture.yaml').is_file():
                    try:
                        meta = yaml.safe_load(path.with_suffix('.capture.yaml').read_bytes())
                        if isinstance(meta, dict):
                            name += ' ' + str(meta.get('original_filename', '')) + ' ' + str(meta.get('source_url', ''))
                    except (OSError, yaml.YAMLError):
                        # A matching file still gets a provenance check in describe_pdf.
                        pass
                yield path, normalize(name)


def describe_pdf(path):
    digest = _sha256(path)
    result = dict(sha256=digest, bytes=path.stat().st_size)
    with open_drawing(path) as doc:
        result['pages'] = doc.page_count
    record = path.with_suffix('.capture.yaml')
    if not record.exists() and path.name == 'datasheet.pdf':
        record = path.with_name('datasheet_source.yaml')
    if record.exists():
        meta = yaml.safe_load(record.read_bytes())
        if not isinstance(meta, dict) or meta.get('sha256') != digest:
            raise ValueError(f'Provenance hash mismatch in {record}')
        result['source_url'] = meta.get('source_url')
        result['method'] = meta.get('acquisition_method')
    return result


def candidates(row, root, index, terms):
    key = row['id']
    found = {}
    for path in (root/'parts_source'/key/'datasheet.pdf', root/'source_file/datasheets'/f'{key}.pdf',
                 root/'source_file'/f'{key}_datasheet.pdf'):
        if path.is_file():
            found[path] = 'part source'
    if row['local_pdf']:
        found.setdefault(root / row['local_pdf'], 'queue')
    # Keep links from prior reviews visible. Some family PDFs live under another ID.
    for name in re.findall(r'(?:tmp|parts_source|source_file)/[\w./+-]+?\.pdf\b',
                           row['result_evidence'], flags=re.I):
        path = root / name
        if path.resolve().is_relative_to(root.resolve()):
            found.setdefault(path, 'review citation')
    # Match a full MPN or its digit-bearing family stem such as TPS62000.
    names = [row['mpn'], row['lcsc'], *terms]
    names.extend(re.findall(r'\b[a-zA-Z]{2,}\d{3,}', row['mpn'] + ' ' + row['part']))
    tokens = {normalize(s) for s in names if len(normalize(s)) >= 4}
    exact = {normalize(key), normalize(key) + 'datasheet'}
    for path, name in index:
        if name in exact or any(t in name for t in tokens):
            found.setdefault(path, 'name match')
    return found


def find(root, selected, downloads, extra_dirs=(), terms=()):
    index = list(index_pdfs(root, downloads, extra_dirs))
    cache = {}
    for row, action in selected:
        documents, issues = {}, []
        for path, reason in candidates(row, root, index, terms).items():
            relative = str(path.relative_to(root).as_posix()) if path.is_relative_to(root) else str(path)
            if path not in cache:
                try:
                    cache[path] = describe_pdf(path)
                except Exception as error:
                    # One unreadable or missing citation must not suppress other candidates.
                    cache[path] = {'error': str(error)}
            meta = cache[path]
            if 'error' in meta:
                issues.append(dict(path=relative, reason=reason, error=meta['error']))
                continue
            item = documents.setdefault(meta['sha256'], dict(sha256=meta['sha256'], pages=meta['pages'], copies=[]))
            item['copies'].append(dict(path=relative, reason=reason, source_url=meta.get('source_url')))
        yield dict(id=row['id'], status=row['status'], manufacturer=row['manufacturer'], mpn=row['mpn'],
                   lcsc=row['lcsc'], action=action, product_url=row['product_url'],
                   datasheet_url=row['datasheet_url'], listed_pdf=row['local_pdf'],
                   candidates=list(documents.values()), issues=issues)


def search_text(root, terms, extra_dirs=()):
    """Find opaque filenames by page content. Never index personal Downloads by default."""
    tokens = {term: normalize(term) for term in terms}
    if not terms or any(len(t) < 4 for t in tokens.values()):
        raise ValueError('Use at least four letters or digits per search term')
    cache = root / 'tmp/cad_research/text-v1'
    cache.mkdir(parents=True, exist_ok=True)
    seen, hits, issues = set(), {}, []
    no_text = 0
    for path, _ in index_pdfs(root, None, extra_dirs):
        relative = path.relative_to(root).as_posix() if path.is_relative_to(root) else str(path)
        try:
            digest = _sha256(path)
            if digest in seen:
                if digest in hits and relative not in hits[digest]['copies']:
                    hits[digest]['copies'].append(relative)
                continue
            target = cache / (digest + '.gz')
            if target.exists():
                try:
                    pages = gzip.decompress(target.read_bytes()).decode('ascii').split('\n')
                except (OSError, EOFError, UnicodeError):
                    pages = None
            else:
                pages = None
            if pages is None:
                with open_drawing(path) as doc:
                    pages = [normalize(page.get_text()) for page in doc]
                if path.resolve().is_relative_to(root.resolve()):
                    target.write_bytes(gzip.compress('\n'.join(pages).encode('ascii'), compresslevel=1))
            seen.add(digest)
            no_text += not any(pages)
            matches = {word: [n for n, text in enumerate(pages, 1) if token in text]
                       for word, token in tokens.items()}
            if any(matches.values()):
                hits[digest] = dict(sha256=digest, copies=[relative],
                                    hits={k: v for k, v in matches.items() if v})
        except Exception as error:
            issues.append(dict(path=relative, error=str(error)))
    return dict(unique_pdfs=len(seen), without_searchable_text=no_text, matches=list(hits.values()), issues=issues)


def inspect_pages(path, terms, pages, output):
    import pymupdf
    result = describe_pdf(path)
    if not terms and not pages:
        return result
    with open_drawing(path) as doc:
        if any(n < 1 or n > doc.page_count for n in pages):
            raise ValueError(f'Use physical PDF page numbers from 1 to {doc.page_count}')
        if terms:
            hits = {word: [] for word in terms}
            image_pages = []
            for number, page in enumerate(doc, 1):
                text = ' '.join(page.get_text().casefold().split())
                if not text:
                    image_pages.append(number)
                for term in hits:
                    if term.casefold() in text:
                        hits[term].append(number)
            result.update(hits=hits, no_text_pages=image_pages)
        if pages:
            dest = output / result['sha256']
            dest.mkdir(parents=True, exist_ok=True)
            images = []
            for n in dict.fromkeys(pages):
                page = doc.load_page(n - 1)
                scale = min(3, 3200 / max(page.rect.width, page.rect.height))
                image = dest / f'page_{n}.png'
                page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), alpha=False).save(image)
                images.append(str(image))
            result['rendered_pages'] = images
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    search = commands.add_parser('find', help='Find local PDF candidates for a review ID or blocker batch.')
    scope = search.add_mutually_exclusive_group(required=True)
    scope.add_argument('--batch')
    scope.add_argument('--id')
    scope.add_argument('--all-blocked', action='store_true', help='Read every currently blocked CAD row.')
    search.add_argument('--downloads', type=Path, default=Path.home()/'Downloads')
    search.add_argument('--sheet-dir', type=Path, action='append', default=[])
    search.add_argument('--match', action='append', default=[], help='Extra filename token, minimum four letters/digits.')
    text = commands.add_parser('search', help='Search local PDF page contents for any part or drawing code')
    text.add_argument('terms', nargs='+')
    text.add_argument('--sheet-dir', type=Path, action='append', default=[])
    check = commands.add_parser('inspect', help='Report hash and page count, search text or render physical pages.')
    check.add_argument('pdf', type=Path)
    check.add_argument('--find', action='append', default=[])
    check.add_argument('--pages', type=int, nargs='+', default=[])
    check.add_argument('--output-dir', type=Path, default=ROOT/'tmp/cad_research/pages')
    args = parser.parse_args()
    try:
        if args.command == 'find':
            if any(len(normalize(token)) < 4 for token in args.match):
                parser.error('Use at least four letters or digits in --match')
            records = list(select(ROOT, args.batch, args.id, args.all_blocked))
            result = list(find(ROOT, records, args.downloads, args.sheet_dir, args.match))
        elif args.command == 'search':
            result = search_text(ROOT, args.terms, args.sheet_dir)
        else:
            result = inspect_pages(args.pdf, args.find, args.pages, args.output_dir)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, RuntimeError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
