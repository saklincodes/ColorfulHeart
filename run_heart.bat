@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>&1
if %errorlevel%==0 (
    py heart_turtle.py
    goto :end
)

where python >nul 2>&1
if %errorlevel%==0 (
    python heart_turtle.py
    goto :end
)

echo Python was not found.
echo Install Python from https://www.python.org/downloads/
echo During installation, enable "Add python.exe to PATH".
pause

:end
endlocal
