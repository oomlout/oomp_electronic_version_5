"""Local research assignments and a single commit point for ranked writers."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile

from kicad_agents.ranked_intake import ROOT, ranked_batches


@contextmanager
def writer_lock(root):
    """The OS releases this lock even after a crash. Keep its inode stable."""
    directory = root / "tmp" / "ranked_work"
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / "writer.lock").open("a+b") as stream:
        stream.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise RuntimeError("Another ranked writer is active. Retry after it finishes.") from exc
        yield directory


def read_claims(directory):
    path = directory / "claims.json"
    return json.loads(path.read_bytes()) if path.exists() else {}


def save_claims(directory, claims):
    with NamedTemporaryFile(dir=directory, delete=False) as stream:
        path = Path(stream.name)
        stream.write(json.dumps(claims, indent=2).encode())
    try:
        path.replace(directory / "claims.json")
    finally:
        path.unlink(missing_ok=True)


def assign(root, action, worker, rank=None, batch=None, note=""):
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,48}", worker):
        raise ValueError("Supply a short worker name")
    with writer_lock(root) as directory:
        claims = read_claims(directory)
        if action == "claim":
            jobs = ranked_batches(root)
            if batch is not None and not any(folder.name == batch for folder in jobs):
                raise ValueError(f"Unknown ranked batch {batch}")
            available = {n: folder for folder, rows in jobs.items() for n, (_, row, _) in rows.items()
                         if row["status"] == "pending" and str(n) not in claims
                         and (batch is None or folder.name == batch)}
            if rank is None:
                rank = min(available, default=None)
                if rank is None:
                    return {"claim": None, "reason": "No unclaimed pending ranks in scope"}
            if rank not in available:
                raise ValueError(f"Rank {rank} is not available")
            folder = available[rank]
            workspace = root / "tmp" / folder.name / f"{rank:03}" / "research" / worker
            workspace.mkdir(parents=True, exist_ok=True)
            claims[str(rank)] = dict(rank=rank, batch=folder.name, worker=worker, state="research",
                                     workspace=workspace.relative_to(root).as_posix(),
                                     claimed_utc=datetime.now(timezone.utc).isoformat())
        claim = claims.get(str(rank))
        if not claim or claim["worker"] != worker:
            raise ValueError("Supply the rank and its assigned worker")
        if action == "submit":
            if not note.strip():
                raise ValueError("Give evidence paths, decisions and outstanding checks")
            claim.update(state="ready", note=note)
        elif action == "release":
            del claims[str(rank)]
            claim.update(state="released")
        save_claims(directory, claims)
        return claim


@contextmanager
def registration(root, folder, ranks, worker):
    """Claimed ranks require an explicit handoff. Leave claims intact on failure."""
    with writer_lock(root) as directory:
        claims = read_claims(directory)
        for rank in ranks:
            claim = claims.get(str(rank))
            if (claim or worker) and (not claim or claim["worker"] != worker
                                      or claim["batch"] != folder.name or claim["state"] != "ready"):
                raise ValueError(f"Check assignment and submission for rank {rank} before recording")
        yield
        if worker:
            for rank in ranks:
                del claims[str(rank)]
            save_claims(directory, claims)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("list")
    for action in ("claim", "submit", "release"):
        command = sub.add_parser(action)
        command.add_argument("--worker", required=True)
        command.add_argument("--rank", type=int, required=action != "claim")
        if action == "claim":
            command.add_argument("--batch")
        if action == "submit":
            command.add_argument("--note", required=True)
    args = parser.parse_args()
    try:
        result = (read_claims(ROOT / "tmp/ranked_work") if args.action == "list"
                  else assign(ROOT, **vars(args)))
    except (ValueError, RuntimeError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
