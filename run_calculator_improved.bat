@echo off
title Floward Refund Calculator
color 0D

echo.
echo ========================================
echo   Floward Refund Calculator
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    color 0C
    echo.
    echo ============================================
    echo   ERROR: Python is NOT installed!
    echo ============================================
    echo.
    echo Python is required to run this calculator.
    echo.
    echo Please follow these steps:
    echo.
    echo 1. Open this file: INSTALL_PYTHON.md
    echo 2. Follow the instructions to install Python
    echo 3. Run this file again
    echo.
    echo Quick Install:
    echo   Go to: https://www.python.org/downloads/
    echo   Download Python and install it
    echo   IMPORTANT: Check "Add Python to PATH" during install!
    echo.
    echo ============================================
    echo.
    pause
    exit /b 1
)

echo [OK] Python is installed!
python --version
echo.

REM Check if in correct directory
if not exist "app_streamlit.py" (
    echo [ERROR] Cannot find app_streamlit.py
    echo Please run this file from C:\Projects
    echo.
    pause
    exit /b 1
)

echo [OK] Found calculator files
echo.

REM Check if streamlit is installed
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo [INSTALLING] Required packages...
    echo This will take 1-2 minutes...
    echo.
    python -m pip install -r requirements.txt
    if errorlevel 1 (
        color 0C
        echo.
        echo [ERROR] Failed to install packages
        echo.
        echo Please check your internet connection and try again.
        echo.
        pause
        exit /b 1
    )
    echo.
    echo [OK] Packages installed successfully!
    echo.
) else (
    echo [OK] All packages are installed
    echo.
)

echo ========================================
echo   Starting calculator...
echo   The app will open in your browser.
echo ========================================
echo.
echo To STOP the calculator:
echo   - Close this window, or
echo   - Press Ctrl+C
echo.
echo ========================================
echo.

REM Run Streamlit
python -m streamlit run app_streamlit.py

REM If streamlit exits with error
if errorlevel 1 (
    color 0C
    echo.
    echo ============================================
    echo   Calculator stopped with an error
    echo ============================================
    echo.
    echo Please contact IT Support if this continues.
    echo.
    pause
)


