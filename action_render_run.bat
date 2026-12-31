@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if exist ".git" (
  echo Updating the catalogue before render setup...
  git pull --ff-only --no-autostash
  if errorlevel 1 goto :pull_failed
  rem Find the entry point again in case the pull updated this batch file.
  goto :render
)
echo No Git checkout here. Using the portable render snapshot.
:render
if not exist "tmp\intake_render_env\Scripts\python.exe" (
  py -3.12 -m venv "tmp\intake_render_env"
  if errorlevel 1 goto :fail
  "tmp\intake_render_env\Scripts\python.exe" -m pip install -r requirements-intake-render.txt
  if errorlevel 1 goto :fail
)
"tmp\intake_render_env\Scripts\python.exe" -B -X utf8 kicad_agents\cpu_limit_50.py "tmp\intake_render_env\Scripts\python.exe" -B -u -X utf8 queue\project_candidates_2026_12_26\render_on_faster_pc.py %*
if errorlevel 1 goto :fail
echo Finished. Bring faster_pc_render_results.zip back for review.
pause
exit /b 0
:fail
echo A setup or rendering step failed. Keep the logs and results; see the instructions.
pause
exit /b 1

:pull_failed
echo Git pull failed. Resolve the update and rerun this launcher. No render jobs started.
pause
exit /b 1
