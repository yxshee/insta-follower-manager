@echo off
REM Installation script for Instagram Follower Manager (Windows)

echo ==================================
echo Instagram Follower Manager Setup
echo ==================================
echo.

REM Check Python
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo X Python is not installed. Please install Python 3.7 or higher.
    pause
    exit /b 1
)

for /f "tokens=2" %%I in ('python --version 2^>^&1') do set PYTHON_VERSION=%%I
echo √ Found Python %PYTHON_VERSION%
echo.

REM Check pip
echo Checking pip installation...
pip --version >nul 2>&1
if errorlevel 1 (
    echo X pip is not installed. Please install pip.
    pause
    exit /b 1
)
echo √ pip is installed
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo X Failed to install dependencies
    pause
    exit /b 1
)
echo √ Dependencies installed successfully
echo.

REM Create config file
if not exist config.json (
    echo Creating configuration file...
    copy examples\config.example.json config.json >nul
    echo √ Created config.json from example
    echo.
    echo ! IMPORTANT: Edit config.json with your Instagram credentials:
    echo    - Update 'username' with your Instagram username
    echo    - Update 'password' with your Instagram password
    echo.
) else (
    echo i config.json already exists, skipping...
    echo.
)

REM Create logs directory
if not exist logs (
    mkdir logs
    echo √ Created logs directory
) else (
    echo i logs directory already exists
)
echo.

echo ==================================
echo √ Setup completed successfully!
echo ==================================
echo.
echo Next steps:
echo 1. Edit config.json with your Instagram credentials
echo 2. Run: python run.py --help
echo 3. Try a dry run first: python run.py --remove-followers --dry-run
echo.
echo Documentation:
echo    - README.md: Complete documentation
echo    - docs\QUICKSTART.md: Quick start guide
echo    - docs\SECURITY.md: Security best practices
echo.
pause
