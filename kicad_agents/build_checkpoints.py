"""Publish completed catalogue outputs through the staged PowerShell uploader."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def _chunks(paths):
    """Leave room for quoting and Git options on the Windows command line."""
    group, size = [], 0
    for path in paths:
        if group and size + len(path) > 16000:
            yield group
            group, size = [], 0
        group.append(path)
        size += len(path) + 3
    if group:
        yield group


def _part_output(path):
    if path in ('working.yaml', 'web.yaml', 'README.md'):
        return True
    if re.fullmatch(r'label_drawer_[\w.]+\.svg', path):
        return True
    if path in ('data/label_drawer.yaml', 'data/intake_assets.yaml', 'data/datasheet.pdf'):
        return True
    if re.fullmatch(r'data/working_svg_[\w.-]+\.(svg|png)', path):
        return True
    if path.startswith('data/kicad/previous_generated/'):
        return False
    if path.startswith('data/kicad/'):
        return not path.endswith(('.step', '_3d.png'))
    return path.startswith(('data/drawings/', 'data/kicad_models/'))


def _shared_output(path):
    if path.startswith('navigation/'):
        return path.endswith('/README.md')
    if path.startswith('kicad_libraries/'):
        return (path.endswith('.kicad_mod') or path.split('/', 1)[1] in {
            'OOMP.kicad_sym', 'fp-lib-table', 'sym-lib-table', 'README.md',
            'LICENSE.md', 'NEEDS_REVIEW.md', 'manifest.yaml', 'manifest.json',
        })
    return path in ('report/drawing_coverage.csv', 'report/drawing_coverage.json')


class Checkpoints:
    def __init__(self, root, interval):
        self.root = Path(root)
        self.interval = interval
        self.pending = []
        self.count = self.total = 0
        self.script = self.root / 'action_commit_in_stages.ps1'
        self.shell = shutil.which('pwsh') or shutil.which('powershell.exe')
        if not self.script.is_file() or not self.shell:
            raise RuntimeError('Checkpoint sync requires PowerShell and action_commit_in_stages.ps1')
        self.branch = self._git('branch', '--show-current').decode().strip()
        if not self.branch:
            raise RuntimeError('Checkpoint sync requires a checked-out branch')
        self._git('remote', 'get-url', 'origin')
        print(f'Syncing generated outputs to origin/{self.branch} every {interval} completed parts.', flush=True)

    def _git(self, *args):
        return subprocess.check_output(['git', '--literal-pathspecs', *args], cwd=self.root)

    def _changed(self, paths):
        for group in _chunks(paths):
            for command in (('diff', '--no-renames', '--name-only'),
                            ('ls-files', '--others', '--exclude-standard')):
                names = self._git(*command, '-z', '--', *group)
                for raw in names.split(b'\0'):
                    if raw:
                        yield raw.decode('utf-8')

    def completed(self, name):
        if not re.fullmatch(r'(electronic|mechanical)_[a-zA-Z0-9_-]+', name):
            raise ValueError(f'Unexpected component folder for sync: {name!r}')
        self.pending.append(name)
        self.total += 1
        if len(self.pending) == self.interval:
            self._sync()

    def finish(self, documentation):
        # Even an exact multiple still needs the shared indexes at the end.
        self._sync(documentation)

    def _sync(self, documentation=None):
        paths = [f'parts/{name}' for name in self.pending]
        sources = {f'parts_source/{name}/working.yaml' for name in self.pending}
        files = set()
        for path in self._changed([*paths, *sorted(sources)]):
            if path in sources or (path.startswith('parts/') and _part_output(path.split('/', 2)[-1])):
                files.add(path)
        if documentation is not None:
            shared = ['navigation', 'kicad_libraries', 'report/drawing_coverage.csv',
                      'report/drawing_coverage.json']
            files.update(path for path in self._changed(shared) if _shared_output(path))
            docs = {path for path in documentation if path.startswith('helper/')}
            files.update(path for path in self._changed(sorted(docs)) if path in docs)
        if any('\n' in path or '\r' in path for path in files):
            raise ValueError('Cannot sync filenames containing line breaks')
        print(f'Checkpoint {self.count + 1} at {self.total} completed parts, {len(files)} changed files.', flush=True)
        with tempfile.TemporaryDirectory(prefix='oomp-sync-') as temp:
            manifest = Path(temp) / 'outputs.txt'
            manifest.write_text('\n'.join(sorted(files)), encoding='utf-8')
            subprocess.run([self.shell, '-NoProfile', '-NonInteractive', '-ExecutionPolicy', 'Bypass',
                            '-File', str(self.script), '-PathsFile', str(manifest),
                            '-ExpectedBranch', self.branch], cwd=self.root, check=True)
        self.pending.clear()
        self.count += 1
