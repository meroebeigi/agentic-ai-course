@echo off
cd /d "%~dp0"
if not defined COURSE_ENV_FILE if not exist ".env" set "COURSE_ENV_FILE=%USERPROFILE%\Documents\class4\.env"
set "PY=%USERPROFILE%\AppData\Local\Programs\Python\Python313\python.exe"
if not exist "%PY%" set "PY=python"
"%PY%" -X utf8 demo.py
set "result=%errorlevel%"
pause
exit /b %result%
