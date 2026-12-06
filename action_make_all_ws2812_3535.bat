@echo off
setlocal
cd /d "%~dp0"
echo Building the SK6812MINI-E 3535 RGB LED through the OOMP make-all pipeline...
python -u "%~dp0action_make_all.py" --part electronic_led_3535_rgb_sk6812_opsco_optoelectronics_sk6812mini_e
set "build_exit_code=%errorlevel%"
echo.
if not "%build_exit_code%"=="0" (echo Build failed with exit code %build_exit_code%.) else (echo Build completed successfully.)
pause
exit /b %build_exit_code%
