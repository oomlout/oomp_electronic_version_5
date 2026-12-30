"""Make All with 3D deferred and staged GitHub checkpoints on full runs."""
import sys

import action_make_all


def arguments(argv):
    single = any(arg == "--part" or arg.startswith("--part=") for arg in argv)
    interval = [] if single else ["--sync-every", "250"]
    return ["--no-render", *interval, *argv]


if __name__ == "__main__":
    sys.argv[1:] = arguments(sys.argv[1:])
    sys.exit(action_make_all.run_with_log())
