"""Launch the shared ranked tools with a batch selection scoped to the child."""
from pathlib import Path
import os
import subprocess
import sys


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    commands = ("progress", "finish", "check_scenes", "check_cad")
    if len(sys.argv) < 2 or sys.argv[1] not in commands:
        raise SystemExit("Choose a command from " + ", ".join(commands))
    script = here.parent / "301_600" / (sys.argv[1] + ".py")
    raise SystemExit(subprocess.call(
        [sys.executable, "-B", "-X", "utf8", script, *sys.argv[2:]],
        env=dict(os.environ, OOMP_RANKED_BATCH=here.name)))
