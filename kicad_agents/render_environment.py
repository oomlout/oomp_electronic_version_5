"""Set up and check a renderer's own Windows Python environment."""
import hashlib
from pathlib import Path
import subprocess
import sys
import venv


ROOT = Path(__file__).resolve().parents[1]
REQUIREMENTS = ROOT / "requirements-intake-render.txt"
PROBE = "import cadquery, cv2, mitsuba, pypdf, PIL, yaml"


def ensure_environment(env, requirements=REQUIREMENTS):
    python = env / "Scripts/python.exe"
    marker = env / "requirements.sha256"
    expected = hashlib.sha256(requirements.read_bytes()).hexdigest()
    if not python.is_file():
        print(f"Creating render environment in {env}", flush=True)
        venv.create(env, with_pip=True)

    # A previous install may have stopped after creating python.exe, or a
    # dependency may have been removed since the last successful install.
    probe = [python, "-I", "-B", "-c", PROBE]
    if marker.is_file() and marker.read_bytes() == expected.encode("ascii"):
        if subprocess.run(probe, cwd=env, capture_output=True).returncode == 0:
            return python
        print("Render dependency check failed. Retrying setup.", flush=True)

    print(f"Checking and installing render packages in {env}", flush=True)
    if subprocess.run([python, "-m", "pip", "--version"], cwd=env, capture_output=True).returncode:
        subprocess.run([python, "-m", "ensurepip", "--upgrade"], cwd=env, check=True)
    subprocess.run([python, "-m", "pip", "install", "--disable-pip-version-check",
                    "--prefer-binary", "-r", requirements], cwd=env, check=True)
    if subprocess.run(probe, cwd=env).returncode:
        raise SystemExit(f"Render imports still failed. Rename only {env} and rerun "
                         "the launcher to create a clean environment. Keep your results.")
    marker.write_text(expected, encoding="ascii")
    return python


if __name__ == "__main__":
    try:
        ensure_environment(ROOT / "tmp/intake_render_env")
    except subprocess.CalledProcessError as exc:
        sys.exit(f"Render setup failed (exit {exc.returncode}). Check the output above and rerun.")
