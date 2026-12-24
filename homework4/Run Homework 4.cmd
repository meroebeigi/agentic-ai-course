@echo off
cd /d "%~dp0"
if not defined COURSE_ENV_FILE if not exist ".env" set "COURSE_ENV_FILE=%USERPROFILE%\Documents\class4\.env"
set "PY=%USERPROFILE%\AppData\Local\Programs\Python\Python313\python.exe"
if not exist "%PY%" set "PY=python"
"%PY%" -X utf8 exercise1.py
if errorlevel 1 goto failed
"%PY%" -X utf8 experiment.py
if errorlevel 1 goto failed
choice /M "Start the bonus chatbot (type quit to stop)"
if errorlevel 2 exit /b 0
"%PY%" -X utf8 chatbot.py
if errorlevel 1 goto failed
exit /b 0
:failed
echo Check your connection, private settings and API quota.
pause
exit /b 1
