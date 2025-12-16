@echo off
echo ========================================
echo   Allow Floward Calculator in Firewall
echo ========================================
echo.
echo This will add a firewall rule to allow
echo other devices to access the calculator.
echo.
echo You need to run this as Administrator!
echo.
pause

netsh advfirewall firewall add rule name="Floward Calculator - Streamlit" dir=in action=allow protocol=TCP localport=8501

if %errorlevel% == 0 (
    echo.
    echo ========================================
    echo   SUCCESS! Firewall rule added.
    echo ========================================
    echo.
    echo Your team can now access the calculator at:
    echo   http://192.168.40.87:8501
    echo.
) else (
    echo.
    echo ========================================
    echo   FAILED! Please run as Administrator
    echo ========================================
    echo.
    echo Right-click this file and select:
    echo "Run as administrator"
    echo.
)

pause




