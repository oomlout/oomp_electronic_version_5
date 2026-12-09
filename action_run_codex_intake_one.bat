@echo off
setlocal
python "%~dp0kicad_agents\astra_part_intake.py" --count 1
exit /b %errorlevel%
