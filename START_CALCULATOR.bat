@echo off
title Floward Refund Calculator
color 0D

echo.
echo ========================================
echo   Starting Floward Calculator
echo ========================================
echo.
echo The calculator will be available at:
echo.
echo   For You:          http://localhost:8501
echo   For Your Team:    http://192.168.40.87:8501
echo.
echo Press Ctrl+C to stop the calculator
echo.
echo ========================================
echo.

cd /d C:\Projects
python -m streamlit run app_streamlit.py

pause




