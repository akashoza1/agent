@echo off
REM Quick setup script for Mini AI Agent Demo (Windows)

echo.
echo 🤖 Mini AI Agent - Setup Script
echo ================================
echo.

REM Check Python
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% == 0 (
    set PYTHON=python
    echo ✓ Found Python
) else (
    echo ❌ Python not found. Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

REM Show Python version
%PYTHON% --version
echo.

REM Install requirements
echo Installing required packages...
%PYTHON% -m pip install -r requirements.txt
if %errorlevel% == 0 (
    echo ✓ Packages installed successfully
) else (
    echo ❌ Failed to install packages
    pause
    exit /b 1
)
echo.

REM Create .env if it doesn't exist
if not exist .env (
    echo Creating .env file...
    copy .env.example .env
    echo ✓ Created .env file
    echo.
    echo ⚠️  IMPORTANT: Edit .env and add your OpenAI API key!
    echo    Get your key from: https://platform.openai.com/api-keys
    echo.
) else (
    echo ✓ .env file already exists
    echo.
)

REM Final instructions
echo Setup complete! 🎉
echo.
echo Next steps:
echo 1. Edit .env and add your OpenAI API key
echo 2. Run the demo: %PYTHON% agent_demo.py
echo.
echo For help, see QUICKSTART.md or README.md
echo.
pause
