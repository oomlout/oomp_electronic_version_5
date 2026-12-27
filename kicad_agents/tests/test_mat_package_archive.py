import hashlib
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

from kicad_agents import mat_package


def sha(data):
    return hashlib.sha256(data).hexdigest()


def test_archived_split_renderer_loads_verified_historical_texture(tmp_path):
    root = tmp_path
    archive = root / 'source_file/display_render/renderer_versions'
    archive.mkdir(parents=True)
    current = root / 'helper/render/studio/textures.py'
    current.parent.mkdir(parents=True)
    current.write_text('marker = "new"\n', encoding='utf-8')
    old_bytes = (b'import hashlib\nfrom pathlib import Path\nmarker = "old"\n'
                 b'def digest(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()\n')
    old_hash = sha(old_bytes)
    old_path = archive / (old_hash + '.py')
    old_path.write_bytes(old_bytes)
    renderer_bytes = (
        'from pathlib import Path\n'
        'from helper.render.studio.textures import digest, marker\n'
        'ROOT = Path(__file__).resolve().parents[1]\n'
        f'RENDER_SOURCES = {{"helper/render/studio/textures.py": "{old_hash}"}}\n'
        'assert digest(ROOT / "helper/render/studio/textures.py") == '
        'RENDER_SOURCES["helper/render/studio/textures.py"]\n'
        'selected_marker = marker\n'
    ).encode()
    renderer_hash = sha(renderer_bytes)
    renderer_path = archive / (renderer_hash + '.py')
    renderer_path.write_bytes(renderer_bytes)
    original_texture = sys.modules.get('helper.render.studio.textures')
    with patch.object(mat_package, 'ROOT', root), patch.object(
            mat_package.display_render, '__file__', str(root / 'kicad_agents/display_render.py')):
        renderer = mat_package.checked_renderer(renderer_path, renderer_hash)
        assert renderer.ROOT == root
        assert renderer.selected_marker == 'old'
        assert sys.modules.get('helper.render.studio.textures') is original_texture
        old_path.write_bytes(b'tampered')
        with pytest.raises(ValueError, match='texture helper unavailable'):
            mat_package.checked_renderer(renderer_path, renderer_hash)
