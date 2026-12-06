@echo off
rem Double-click to build the Guava OS ISO on Windows (uses WSL 2; add -Docker to use Docker Desktop).
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0build-iso-windows.ps1" %*
echo.
pause
