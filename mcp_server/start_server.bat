@echo off
setlocal
cd /d "%~dp0.."
if not exist "mcp_server\.venv\Scripts\python.exe" (
    echo Complete the setup in mcp_server\README.md first.
    pause
    exit /b 1
)
echo Starting OOMP. Keep this window open. Press Ctrl+C to stop.
echo Browser: http://oompmcp.bv:8899/
echo MCP:     http://oompmcp.bv:8899/mcp
"mcp_server\.venv\Scripts\python.exe" -m mcp_server serve
if errorlevel 1 pause
