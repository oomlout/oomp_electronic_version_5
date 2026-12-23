import re

from mcp_server.catalog import Limit, Offset, Query, catalog, normalize, page, summary, tokens


def working(query: Query = "", category: Query = "", limit: Limit = 10, offset: Offset = 0) -> dict:
    """Search OOMP by all terms, exact codes first. Optional exact category. Empty query browses."""
    db = catalog()
    # A numeric value such as 10000 must not also match 10000000.
    terms = [re.compile(rf"(?<!\d){term}(?!\d)" if term.isdecimal() else re.escape(term))
             for term in tokens(query)]
    exact = set(db.exact.get(normalize(query), []))
    matches = []
    for key, record in db.records.items():
        if category and normalize(record.get("category", "")) != normalize(category):
            continue
        if key in exact or not query.strip() or (terms and all(t.search(db.text[key]) for t in terms)):
            matches.append(key)
    matches.sort(key=lambda key: (key not in exact, key))
    result = page(matches, offset, limit)
    result["items"] = [summary(db.records[key]) for key in result["items"]]
    return result
