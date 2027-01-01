@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if exist ".git" (
  echo Updating the catalogue before scanning for missing renders...
  git pull --ff-only --no-autostash
  if errorlevel 1 goto :pull_failed
  rem Find the entry point again in case the pull updated this batch file.
  goto :render
)
echo No Git checkout here. Scanning the local snapshot.
:render
echo Render queue: C:\oomp_render\gpu_renders
echo Completed renders go to parts\^<id^>\data\display_render after validation.
set "PYTHONDONTWRITEBYTECODE=1"
py -3.12 -B -u -X utf8 -m kicad_agents.render_missing %*
set "result=%errorlevel%"
if "%~1"=="" pause
exit /b %result%

:pull_failed
echo Git pull failed. Resolve the update and rerun this launcher. No render jobs started.
if "%~1"=="" pause
exit /b 1
