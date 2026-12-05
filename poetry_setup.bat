@echo off
REM Batch file to set up Python and Poetry, shared by the other Poetry batch files.
REM Leaves PYTHON_EXE set. Expects the current directory to be the project directory.

REM Require the desired version of Python, while allowing a newer version.
REM Should be in sync with pyproject.toml.
set REQUIRED_PYTHON=3.15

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
    echo Python %REQUIRED_PYTHON% or newer is required.
    echo Installing Python %REQUIRED_PYTHON%.
    py install %REQUIRED_PYTHON%
    call :find_python
)
if not defined PYTHON_EXE (
    echo Python %REQUIRED_PYTHON% or newer is not available.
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
REM Find a PYTHON_EXE that meets the requirement.
set PYTHON_EXE=
REM Prefer the Python that "py" runs by default, which can be newer.
for /f "tokens=* usebackq" %%i in (`py -c "import sys; sys.version_info[:2] >= tuple(map(int, '%REQUIRED_PYTHON%'.split('.'))) and print(sys.executable)"`) do set PYTHON_EXE=%%i
if defined PYTHON_EXE exit /b
REM Otherwise use the required version, which is installed but not the default.
for /f "tokens=* usebackq" %%i in (`py -%REQUIRED_PYTHON% -c "import sys; print(sys.executable)" 2^>nul`) do set PYTHON_EXE=%%i
exit /b
