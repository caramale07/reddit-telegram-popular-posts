@echo off
REM Quick setup script for Windows

echo Reddit-Telegram Popular Posts - Setup Script
echo =============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X Python is not installed. Please install Python 3.8 or higher.
    exit /b 1
)

echo [OK] Python found
python --version
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Create .env from example
if not exist .env (
    echo Creating .env file from template...
    copy .env.example .env
    echo [OK] .env file created. Please edit it with your API credentials.
) else (
    echo [!] .env file already exists. Skipping...
)

REM Create data directory
if not exist data mkdir data
if not exist logs mkdir logs

echo.
echo =============================================
echo [OK] Setup complete!
echo.
echo Next steps:
echo 1. Edit the .env file with your API credentials
echo 2. Run 'venv\Scripts\activate.bat' to activate the virtual environment
echo 3. Run 'python main.py' to start the bot
echo.
pause
