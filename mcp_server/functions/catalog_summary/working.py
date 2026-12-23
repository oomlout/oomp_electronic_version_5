from collections import Counter

from mcp_server.catalog import catalog


def working() -> dict:
    """Count indexed components by category and report invalid record count and sample IDs."""
    db = catalog()
    counts = Counter(str(r.get("category", "unknown")) for r in db.records.values())
    return {"components": len(db.records), "categories": dict(sorted(counts.items())),
            "invalid": len(db.errors), "invalid_sample": db.errors[:10]}
