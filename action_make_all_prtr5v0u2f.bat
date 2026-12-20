@echo off
setlocal
cd /d "%~dp0"
echo Building the Nexperia PRTR5V0U2F,115 ESD protection array through the OOMP make-all pipeline...
python -u "%~dp0action_make_all.py" --part electronic_diode_tvs_array_sot_886_nexperia_prtr5v0u2f_115
set "build_exit_code=%errorlevel%"
echo.
if not "%build_exit_code%"=="0" (echo Build failed with exit code %build_exit_code%.) else (echo Build completed successfully.)
pause
exit /b %build_exit_code%
