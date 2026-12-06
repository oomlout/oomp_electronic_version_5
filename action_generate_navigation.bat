@echo off
setlocal
cd /d "%~dp0"
echo Regenerating OOMP navigation pages...
python -u "%~dp0action_generate_navigation.py" %*
set "build_exit_code=%errorlevel%"
echo.
if not "%build_exit_code%"=="0" (echo Navigation generation failed with exit code %build_exit_code%.) else (echo Navigation generation completed successfully.)
pause
exit /b %build_exit_code%
