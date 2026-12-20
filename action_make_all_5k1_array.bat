@echo off
setlocal
cd /d "%~dp0"
echo Building the 5.1 kOhm resistor array through the OOMP make-all pipeline...
python -u "%~dp0action_make_all.py" --part electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin
set "build_exit_code=%errorlevel%"
echo.
if not "%build_exit_code%"=="0" (echo Build failed with exit code %build_exit_code%.) else (echo Build completed successfully.)
pause
exit /b %build_exit_code%
