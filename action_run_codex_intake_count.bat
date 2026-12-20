@echo off
setlocal
python "%~dp0kicad_agents\astra_part_intake.py" --ask-count
exit /b %errorlevel%
