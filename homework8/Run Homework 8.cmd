@echo off
cd /d "%~dp0"
set "PY=..\homework6\.venv\Scripts\python.exe"
if not exist "%PY%" set "PY=python"
"%PY%" -X utf8 assistant.py
set "result=%errorlevel%"
if /i not "%~1"=="--no-pause" pause
exit /b %result%
