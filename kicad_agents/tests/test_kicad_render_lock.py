import subprocess
import sys
import threading
from pathlib import Path


def test_render_lock_serializes_processes():
    root = Path(__file__).resolve().parents[2]
    code = (
        'from kicad_agents.kicad_render_action import render_lock; '
        'import time; '
        'lock = render_lock(); lock.__enter__(); '
        'print("acquired", flush=True); '
        'input(); lock.__exit__(None, None, None)'
    )
    processes = []
    try:
        for _ in range(2):
            processes.append(subprocess.Popen(
                [sys.executable, '-u', '-c', code], cwd=root,
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
            ))
            if len(processes) == 1:
                assert processes[0].stdout.readline().strip() == 'acquired'
        # The second process cannot acquire until the first releases the lock.
        acquired = threading.Event()
        reader = threading.Thread(target=lambda: (processes[1].stdout.readline(), acquired.set()), daemon=True)
        reader.start()
        assert not acquired.wait(timeout=1)
        processes[0].stdin.write('\n')
        processes[0].stdin.flush()
        assert processes[0].wait(timeout=10) == 0
        assert acquired.wait(timeout=10)
        processes[1].stdin.write('\n')
        processes[1].stdin.flush()
        assert processes[1].wait(timeout=10) == 0
    finally:
        for process in processes:
            if process.poll() is None:
                process.kill()
                process.wait()
