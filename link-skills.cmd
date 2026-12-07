@echo off
rem Doppio clic per collegare le skill a Claude Code e Codex.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0link-skills.ps1"
echo.
pause
