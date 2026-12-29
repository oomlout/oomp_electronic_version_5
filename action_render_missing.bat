@echo off
setlocal
cd /d "%~dp0"
set "PYTHONDONTWRITEBYTECODE=1"
py -3.12 -B -u -X utf8 -m kicad_agents.render_missing %*
set "result=%errorlevel%"
if "%~1"=="" pause
exit /b %result%
