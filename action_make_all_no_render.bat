@echo off
setlocal
cd /d "%~dp0"
echo Make All - 2D drawings and catalogue. Full runs sync to origin every 250 parts by default.
python -B -u -X utf8 "%~dp0action_make_all_no_render.py" %*
set "result=%errorlevel%"
if "%~1"=="" pause
exit /b %result%
