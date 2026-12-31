"""Choose Cycles devices in the current process only, without saving preferences."""
import os
from pathlib import Path
import subprocess
import sys


def select_device(scene, prefs):
    """Try the installed Blender backends in order, with GPU-only rendering."""
    if os.environ.get('OOMP_RENDER_BACKEND') != 'scalar':
        for backend in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI', 'METAL'):
            try:
                prefs.compute_device_type = backend
                prefs.refresh_devices()
                devices = [d for d in prefs.devices if d.type == backend]
                if not devices:
                    continue
                for device in prefs.devices:
                    device.use = device.type == backend
                scene.cycles.device = 'GPU'
                print(f"Cycles GPU ({backend})", ', '.join(d.name for d in devices), flush=True)
                return backend
            except (TypeError, RuntimeError, ValueError):
                continue
        print('Cycles CPU fallback. No compatible GPU detected by Blender.', flush=True)
    else:
        print('Cycles CPU requested explicitly.', flush=True)
    scene.cycles.device = 'CPU'
    return 'CPU'


def report_devices(blender):
    """Run before the queue, including on a preflight-only visit."""
    from helper.render.studio.scene import render_variant
    print('Standard studio backend:', render_variant(), flush=True)
    subprocess.run([str(blender), '-b', '--factory-startup', '--python-exit-code', '1',
                    '-P', str(Path(__file__).resolve())], check=True, timeout=120)


if __name__ == '__main__':
    import bpy
    sys.dont_write_bytecode = True
    select_device(bpy.context.scene, bpy.context.preferences.addons['cycles'].preferences)
