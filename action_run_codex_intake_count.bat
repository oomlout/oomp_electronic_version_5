@echo off
setlocal
set "intake_count="
set /p "intake_count=How many parts should be ingested? "
if not defined intake_count (
    echo No count entered. Nothing started.
    pause
    exit /b 1
)
call "C:\gh\oomlout_roboclick\action_run_codex_intake.bat" --count "%intake_count%"
exit /b %errorlevel%
