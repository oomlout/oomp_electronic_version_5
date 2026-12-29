"""Run the Flask interface alongside the SDK's native Streamable HTTP endpoint."""

from a2wsgi import WSGIMiddleware
from flask import Flask, jsonify, render_template, request
from mcp.server.mcpserver.exceptions import ResourceError, ToolError
from mcp.server.transport_security import TransportSecuritySettings
from starlette.datastructures import Headers
from starlette.responses import PlainTextResponse

from .catalog import HERE, catalog
from .registry import invoke, read, schemas
from .request_log import describe_mcp, log_requests, operation, outcome, resource_uri
from .updates import monitor


def create_app(server):
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 65536
    listing = schemas(server)
    names = {tool["name"] for tool in listing}

    def log_entry():
        # a2wsgi exposes the same request scope to Flask and the HTTP logger.
        return request.environ.get("asgi.scope", {}).get("oomp.log", {})

    @app.get("/")
    def index():
        return render_template("index.html", count=len(catalog().records), tools=listing)

    @app.get("/health")
    def health():
        db = catalog()
        log_entry()["outcome"] = f"{len(db.records)} components, {len(names)} tools"
        return jsonify(components=len(db.records), invalid=len(db.errors), tools=len(names),
                       status="ok" if db.records else "empty")

    @app.get("/docs/<audience>")
    def docs(audience):
        filename = {"human": "README.md", "ai": "AI.md"}.get(audience)
        if not filename:
            return jsonify(error="Unknown document"), 404
        return app.response_class((HERE / filename).read_text(encoding="utf-8"), mimetype="text/plain")

    @app.get("/api/tools")
    def tools():
        return jsonify(tools=listing)

    @app.get("/api/resource")
    def resource():
        uri = request.args.get("uri", "")
        if label := resource_uri(uri):
            log_entry()["action"] = "GET /api/resource " + label
        try:
            item = read(server, uri)
        except (ResourceError, ValueError):
            return jsonify(error="Resource unavailable"), 404
        return app.response_class(item.content, mimetype=item.mime_type,
                                  headers={"X-Content-Type-Options": "nosniff"})

    @app.post("/api/tools/<name>")
    def call(name):
        if name not in names:
            return jsonify(error="Unknown tool"), 404
        arguments = request.get_json(silent=True)
        entry = log_entry()
        entry["action"] = "POST /api/tools/" + operation(name, arguments)
        try:
            result = invoke(server, name, arguments)
            entry["outcome"] = outcome(result)
            return jsonify(result)
        except (ValueError, ToolError) as exc:
            return jsonify(error=str(exc)), 400

    return app


def valid_authority(scope, port):
    """Accept the LAN hostname or the socket's actual destination, with a matching origin."""
    address, _ = scope["server"]
    names = {address, "oompmcp.bv"}
    if address == "127.0.0.1":
        names.add("localhost")
    hosts = {f"{name}:{port}" for name in names}
    if port == 80:
        hosts.update(names)
    headers = Headers(scope=scope)
    host = headers.get("host", "").lower()
    origins = headers.getlist("origin")
    return (len(headers.getlist("host")) == 1 and host in hosts
            and (not origins or origins == [f"http://{host}"]))


def http_app(server, port):
    server.middleware.append(describe_mcp)
    # Delegate both SDK header checks to the shared ASGI guard below. The SDK's
    # static allowlist cannot follow changing interface addresses.
    app = server.streamable_http_app(
        stateless_http=True, json_response=False, max_request_body_size=65536,
        transport_security=TransportSecuritySettings(validate_host=False, validate_origin=False),
    )
    app.mount("/", WSGIMiddleware(create_app(server)))

    async def guarded(scope, receive, send):
        if scope["type"] == "lifespan":
            async with monitor(server):
                return await app(scope, receive, send)
        if scope["type"] == "http" and not valid_authority(scope, port):
            return await PlainTextResponse("Forbidden", 403)(scope, receive, send)
        await app(scope, receive, send)

    return log_requests(guarded)
