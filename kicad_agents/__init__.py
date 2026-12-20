"""Reusable agents for extracting and matching modern KiCad projects."""


def __getattr__(name):
    """Resolve the model imports used by the original, hash-pinned render queues."""
    if not name.startswith("display_model_") or not name.isidentifier():
        raise AttributeError(name)

    from importlib import import_module
    from pathlib import Path
    import sys

    short = name.removeprefix("display_model_")
    key = short if short and short[0].isalpha() else "model_" + short
    snapshot = Path(__file__).with_name(name + ".py")
    active = snapshot.parents[1] / "helper" / "three_d" / key / "geometry.py"
    if not active.is_file():
        raise AttributeError(name)
    # Adapters record the digest of the historical path. Never run a different
    # implementation under that digest, even for an unpublished queue.
    if active.read_bytes() != snapshot.read_bytes():
        raise ValueError(f"Review the changed model before rendering: {key}")
    module = import_module(f"helper.three_d.{key}.geometry")
    sys.modules[f"{__name__}.{name}"] = module
    globals()[name] = module
    return module

