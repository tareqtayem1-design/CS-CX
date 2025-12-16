@echo off
echo ========================================
echo   Floward Refund Calculator
echo ========================================
echo.
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from:
    echo https://www.python.org/downloads/
    echo.
    echo IMPORTANT: Check "Add Python to PATH" during installation!
    echo.
    pause
    exit /b 1
)

echo Python found!
echo.
echo Installing/updating required packages...
pip install -r requirements.txt >nul 2>&1

echo.
echo Starting Floward Calculator...
echo The app will open in your browser automatically.
echo.
echo To stop the app, close this window or press Ctrl+C
echo.
streamlit run app_streamlit.py

pause

