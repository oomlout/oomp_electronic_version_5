"""Launch with python -m mcp_server from the checkout root."""

import argparse
import asyncio
import json
import os
import sys

from mcp.server.mcpserver.exceptions import ResourceError, ToolError

from .catalog import catalog
from .registry import discover, invoke, read, schemas
from .updates import monitor


async def stdio(server):
    async with monitor(server):
        await server.run_stdio_async()


def main():
    parser = argparse.ArgumentParser(description="Read-only OOMP component catalogue")
    parser.add_argument("--parts-dir", help="override the generated parts directory")
    commands = parser.add_subparsers(required=True, dest="command")
    serve = commands.add_parser("serve", help="Flask UI, JSON API and Streamable HTTP MCP")
    serve.add_argument("--host", choices=("0.0.0.0", "127.0.0.1"), default="0.0.0.0",
                       help="listen on all IPv4 interfaces (default) or loopback only")
    serve.add_argument("--port", default=8899, type=int, help="HTTP port (default 8899)")
    commands.add_parser("stdio", help="MCP subprocess transport")
    commands.add_parser("list", help="print tool schemas as JSON")
    resource = commands.add_parser("read", help="write resource content to stdout, including binary data")
    resource.add_argument("uri")
    call = commands.add_parser("call", help="invoke a tool locally")
    call.add_argument("name")
    call.add_argument("arguments", nargs="?", default="{}", help="JSON object or - for stdin")
    args = parser.parse_args()
    if args.parts_dir:
        os.environ["OOMP_PARTS_DIR"] = args.parts_dir
    server = discover()
    try:
        if args.command == "stdio":
            asyncio.run(stdio(server))
            return
        if args.command == "read":
            data = read(server, args.uri).content
            sys.stdout.buffer.write(data if isinstance(data, bytes) else data.encode("utf-8"))
            return
        if args.command == "serve":
            import uvicorn
            from .web import http_app
            if not 1 <= args.port <= 65535:
                parser.error("port must be 1..65535")
            catalog()
            uvicorn.run(http_app(server, args.port), host=args.host, port=args.port,
                        proxy_headers=False, ws="none", access_log=False)
            return
        if args.command == "list":
            result = schemas(server)
        else:
            raw = sys.stdin.read() if args.arguments == "-" else args.arguments
            result = invoke(server, args.name, json.loads(raw))
        print(json.dumps(result, indent=2))
    except (ToolError, ResourceError, ValueError, OSError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
