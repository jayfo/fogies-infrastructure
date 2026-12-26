@echo off
REM Batch file to set up Python and Poetry, shared by the other Poetry batch files.
REM Leaves PYTHON_EXE set. Expects the current directory to be the project directory.

REM Require exactly this version of Python, so development is reproducible.
REM Should be in sync with pyproject.toml and the type checker.
set REQUIRED_PYTHON=3.15

REM Require x64 Python, which also runs on Windows ARM64.
REM Some dependencies do not have a Windows ARM64 wheel.
set REQUIRED_ARCH_NAME=x64
set REQUIRED_ARCH_TAG=-64

REM Check if Python Install Manager is installed.
where py >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo Python launcher "py" is not installed or not in PATH.
    echo See DEVELOPMENT.md for instructions.
    pause
    exit /b 1
)

REM Find the required Python. Install if necessary.
call :find_python
if not defined PYTHON_EXE (
    echo Python %REQUIRED_PYTHON% ^(%REQUIRED_ARCH_NAME%^) is required.
    echo Installing Python %REQUIRED_PYTHON% ^(%REQUIRED_ARCH_NAME%^).
    py install %REQUIRED_PYTHON%%REQUIRED_ARCH_TAG%
    call :find_python
)
if not defined PYTHON_EXE (
    echo Python %REQUIRED_PYTHON% ^(%REQUIRED_ARCH_NAME%^) is not available.
    echo See DEVELOPMENT.md for instructions.
    pause
    exit /b 1
)

REM Check if Poetry is available. Install if necessary.
"%PYTHON_EXE%" -m poetry --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo Poetry is not available in "%PYTHON_EXE%".
    echo Installing Poetry using pip.
    "%PYTHON_EXE%" -m pip install poetry
    "%PYTHON_EXE%" -m poetry --version >nul 2>&1
)
if %ERRORLEVEL% NEQ 0 (
    echo Poetry is not available in "%PYTHON_EXE%".
    echo See DEVELOPMENT.md for instructions.
    pause
    exit /b 1
)

REM Use that Python for the environment.
REM Recreate any environment that was made with a different Python.
"%PYTHON_EXE%" -m poetry env use "%PYTHON_EXE%"
if %ERRORLEVEL% NEQ 0 (
    echo Poetry could not use "%PYTHON_EXE%" for this project.
    pause
    exit /b 1
)
echo.
exit /b 0

:find_python
REM Find the PYTHON_EXE for the required version, if installed.
set PYTHON_EXE=
for /f "tokens=* usebackq" %%i in (`py -V:%REQUIRED_PYTHON%%REQUIRED_ARCH_TAG% -c "import sys; print(sys.executable)" 2^>nul`) do set PYTHON_EXE=%%i
exit /b
