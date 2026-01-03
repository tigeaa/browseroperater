@echo off
echo ========================================
echo  Browser Operator Setup (Windows)
echo ========================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed. Please install Python 3.9+
    pause
    exit /b 1
)

echo [1/3] Creating virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

echo [2/3] Installing Python dependencies...
pip install --upgrade pip
pip install -r requirements.txt

echo [3/3] Installing Playwright browsers...
playwright install chromium

echo.
echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo Next steps:
echo   1. Set your API key:
echo      set GOOGLE_API_KEY=your-api-key
echo.
echo   2. Activate virtual environment:
echo      venv\Scripts\activate
echo.
echo   3. Run the tool:
echo      python main.py "your task"
echo.
pause
