@echo off
REM Batch file to update the Poetry lock.

REM Change to the project directory.
cd /d "%~dp0"

REM Set up Python and Poetry.
call "%~dp0poetry_setup.bat"
if errorlevel 1 exit /b 1

REM Update the lock.
"%PYTHON_EXE%" -m poetry lock
exit /b
