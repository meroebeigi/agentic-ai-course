@echo off
cd /d "%~dp0"
if not defined COURSE_ENV_FILE if exist ".env" set "COURSE_ENV_FILE=%CD%\.env"
if not defined COURSE_ENV_FILE if not exist "homework3\.env" set "COURSE_ENV_FILE=%USERPROFILE%\Documents\class4\.env"
"%USERPROFILE%\AppData\Local\Programs\Python\Python313\python.exe" -X utf8 homework3\run_session_03.py
set "result=%errorlevel%"
if /i not "%~1"=="--no-pause" pause
exit /b %result%
