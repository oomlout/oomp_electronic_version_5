"""Archive a connector's prior reference image and its original provenance.

Run only after reviewing a replacement final. Keep the original files intact;
this adds archive copies and source metadata for the generated page template.
"""
import argparse
import copy
import hashlib
import os
from pathlib import Path
import re
import shutil
import tempfile

import yaml

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def archive(part_id):
    if not re.fullmatch(r'electronic_connector_[a-z0-9_]+', part_id):
        raise ValueError('Expected an exact connector ID')
    source = ROOT / 'parts_source' / part_id
    page = ROOT / 'parts' / part_id / 'data'
    path = source / 'working.yaml'
    before_bytes = path.read_bytes()
    before = yaml.safe_load(before_bytes)
    original_image = source / 'model_3d_render.png'
    provenance = before.get('model_3d', {}).get('provenance')
    if provenance not in ('data/model_3d_source.json', 'data/model_3d_source.yaml'):
        raise ValueError('Expected a declared local model provenance file')
    original_provenance = source / Path(provenance).name
    if not all(p.is_file() for p in (original_image, original_provenance,
                                      page / 'model_3d_render.png', page / original_provenance.name)):
        raise FileNotFoundError('Original image or provenance is missing')
    if (sha(original_image) != sha(page / 'model_3d_render.png')
        or sha(original_provenance) != sha(page / original_provenance.name)):
        raise ValueError('Source and catalogue originals differ; review before archiving')
    archived = {'archived_render': 'data/archive/model_3d_render.png',
                'archived_provenance': f'data/archive/{original_provenance.name}'}
    originals = [original_image, original_provenance]
    arrangement = before.get('model_3d', {}).get('arrangement_render')
    if arrangement is not None:
        if arrangement != 'data/model_3d_arrangement.png':
            raise ValueError('Expected the declared local three-strip arrangement image')
        original_arrangement = source / 'model_3d_arrangement.png'
        generated_arrangement = page / 'model_3d_arrangement.png'
        if not original_arrangement.is_file() or not generated_arrangement.is_file():
            raise FileNotFoundError('Original arrangement image is missing')
        if sha(original_arrangement) != sha(generated_arrangement):
            raise ValueError('Source and catalogue arrangement images differ; review before archiving')
        originals.append(original_arrangement)
        archived['archived_arrangement'] = 'data/archive/model_3d_arrangement.png'
    existing = before.get('model_3d', {})
    if any(k in existing and existing[k] != v for k, v in archived.items()):
        raise ValueError('An incompatible archive is already recorded')
    for destdir in (source / 'archive', page / 'archive'):
        destdir.mkdir(parents=True, exist_ok=True)
        for original in originals:
            target = destdir / original.name
            if target.exists():
                if sha(target) != sha(original):
                    raise ValueError('Existing archive differs; preserving it')
            else:
                shutil.copy2(original, target)
    # Preserve unrelated YAML formatting and validate the exact semantic diff.
    missing_archived = {k: v for k, v in archived.items() if k not in existing}
    desired_copies = [{'file_destination': f'archive/{p.name}',
                       'file_source': f'parts_source/{part_id}/archive/{p.name}'}
                      for p in originals]
    current_copies = before.get('file_copy', [])
    for desired in desired_copies:
        if any(entry.get('file_destination') == desired['file_destination'] and entry != desired
               for entry in current_copies):
            raise ValueError('An incompatible archive file copy is already recorded')
    copies = [entry for entry in desired_copies if entry not in current_copies]
    if not missing_archived and not copies:
        return
    newline = b'\r\n' if b'\r\n' in before_bytes else b'\n'
    anchor = b'model_3d:' + newline
    if before_bytes.count(anchor) != 1:
        raise ValueError('Cannot locate a unique model metadata block')
    lines = b''.join(b'  ' + k.encode() + b': ' + v.encode() + newline for k, v in missing_archived.items())
    # Copy entries allow future targeted catalogue regeneration to restore the archive.
    copy_anchor = b'file_copy:' + newline
    if before_bytes.count(copy_anchor) != 1:
        raise ValueError('Cannot locate a unique file copy list')
    copy_lines = b''.join(b'- file_destination: ' + c['file_destination'].encode() + newline
                          + b'  file_source: ' + c['file_source'].encode() + newline for c in copies)
    updated = before_bytes.replace(anchor, anchor + lines, 1).replace(copy_anchor, copy_anchor + copy_lines, 1)
    expected = copy.deepcopy(before)
    expected['model_3d'].update(archived)
    expected['file_copy'] = copies + expected['file_copy']
    if yaml.safe_load(updated) != expected:
        raise ValueError('Archive would change unexpected source fields')
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=source, delete=False) as f:
            temp = Path(f.name)
            f.write(updated)
            f.flush()
            os.fsync(f.fileno())
        if path.read_bytes() != before_bytes:
            raise RuntimeError('Source changed while archiving')
        os.replace(temp, path)
    finally:
        if temp is not None and temp.exists():
            temp.unlink()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('part_id')
    archive(parser.parse_args().part_id)
