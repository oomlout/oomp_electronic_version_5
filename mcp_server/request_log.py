"""One console line per HTTP request, using the SDK and Flask's parsed data."""

import asyncio
import logging
from time import perf_counter


logger = logging.getLogger("uvicorn.error")
FIELDS = ("identifier", "query", "category", "pin", "variant", "package", "resistance",
          "capacitance", "voltage", "tolerance", "limit", "offset")


def short(value, limit=48):
    """Keep untrusted text on one line and strip terminal control characters."""
    if not isinstance(value, (str, int, float)):
        return "?"
    text = str(value)
    clean = "".join(c if c.isprintable() else " " for c in text[:limit])
    return clean if len(text) <= limit else clean[:-3] + "..."


def operation(name, arguments):
    fields = [short(name, 64)]
    if isinstance(arguments, dict):
        for key in FIELDS:
            if key in arguments and arguments[key] != "":
                fields.append(f"{key}={short(arguments[key])}")
        for key in ("lines", "identifiers"):
            if isinstance(arguments.get(key), list):
                fields.append(f"{key}={len(arguments[key])}")
    return short(" ".join(fields), 105)


def resource_uri(value):
    if isinstance(value, str) and value.startswith("oomp://"):
        return short(value.split("?", 1)[0].split("#", 1)[0], 80)
    return ""


def outcome(data):
    if not isinstance(data, dict):
        return "ok"
    if isinstance(data.get("items"), list) and "total" in data:
        return f"{len(data['items'])}/{short(data['total'])} matches"
    counts = data.get("counts")
    if isinstance(counts, dict):
        return " ".join(f"{k}={short(counts[k])}" for k in ("found", "ambiguous", "not_found")
                        if k in counts) or "ok"
    if isinstance(data.get("component"), dict):
        return "found " + short(data["component"].get("short_code") or data["component"].get("id"))
    if isinstance(data.get("pins"), list):
        return f"{len(data['pins'])} pins"
    if "updated" in data and "added" in data and "removed" in data:
        return " ".join(f"{k}={short(data[k])}" for k in ("added", "updated", "removed"))
    for key in ("components", "tools", "resources", "prompts"):
        value = data.get(key)
        if isinstance(value, (list, int)):
            return f"{len(value) if isinstance(value, list) else value} {key}"
    return short(data.get("status", "ok"))


async def describe_mcp(ctx, call_next):
    # The HTTP status may already be 200 when a streamed tool reports an error.
    entry = ctx.request.scope.get("oomp.log", {}) if ctx.request is not None else {}
    params = ctx.params or {}
    action = "MCP " + short(ctx.method)
    if ctx.method in ("tools/call", "prompts/get"):
        action += " " + operation(params.get("name"), params.get("arguments"))
    elif uri := resource_uri(params.get("uri")):
        action += " " + uri
    entry["action"] = action
    try:
        result = await call_next(ctx)
    except asyncio.CancelledError:
        entry["outcome"] = "closed" if ctx.method == "subscriptions/listen" else "cancelled"
        raise
    except Exception:
        entry["outcome"] = "MCP error"
        raise
    if isinstance(result, dict):
        entry["outcome"] = "tool error" if result.get("isError") else outcome(result.get("structuredContent", result))
    return result


def log_requests(app):
    async def logged(scope, receive, send):
        if scope["type"] != "http":
            return await app(scope, receive, send)
        start = perf_counter()
        entry = scope["oomp.log"] = {}
        status = 500

        async def observe(message):
            nonlocal status
            if message["type"] == "http.response.start":
                status = message["status"]
            await send(message)

        try:
            await app(scope, receive, observe)
        finally:
            client = scope.get("client") or ("-", 0)
            action = entry.get("action") or f"{scope['method']} {short(scope['path'], 90)}"
            result = "error" if status >= 400 else entry.get("outcome", "ok")
            logger.info("%s  %s -> %s  [%d, %.0f ms]", client[0], action, result, status,
                        (perf_counter() - start) * 1000)

    return logged
