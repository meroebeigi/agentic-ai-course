@echo off
cd /d "%~dp0"
set "PY=..\homework6\.venv\Scripts\python.exe"
if not exist "%PY%" set "PY=python"
"%PY%" -X utf8 replay.py
if errorlevel 1 goto done
"%PY%" -m pytest -q test_safety.py
:done
set "result=%errorlevel%"
if /i not "%~1"=="--no-pause" pause
exit /b %result%
