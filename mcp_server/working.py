"""Absolute-path launcher for desktop MCP clients without a cwd setting."""

import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from mcp_server.__main__ import main

    sys.exit(main())
