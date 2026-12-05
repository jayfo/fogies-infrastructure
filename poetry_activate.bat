@echo off
REM Batch file to activate Poetry environment.

REM Change to the project directory.
cd /d "%~dp0"

REM Set up Python and Poetry.
call "%~dp0poetry_setup.bat"
if errorlevel 1 exit /b 1

REM Display what environment will be activated.
"%PYTHON_EXE%" -m poetry env info
echo.

REM Ensure dependencies are installed.
REM Sync to ensure the environment cannot hide a dependency that is not declared.
"%PYTHON_EXE%" -m poetry sync
if %ERRORLEVEL% NEQ 0 (
    echo Poetry could not sync the environment.
    pause
    exit /b 1
)

REM Use Poetry to get the activation command.
for /f "tokens=* usebackq" %%i in (`""%PYTHON_EXE%" -m poetry env activate"`) do set POETRY_ACTIVATE=%%i

if not defined POETRY_ACTIVATE (
    echo Poetry did not return an activation command.
    echo "%PYTHON_EXE%" -m poetry env activate
    pause
    exit /b 1
)

REM Activate the virtual environment in a command shell.
cmd /k %POETRY_ACTIVATE%
exit /b
