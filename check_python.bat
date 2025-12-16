@echo off
echo Checking Python installation...
echo.

REM Try python command
echo Testing: python --version
python --version 2>nul
if not errorlevel 1 goto :found

REM Try py command (Windows Python Launcher)
echo.
echo Testing: py --version
py --version 2>nul
if not errorlevel 1 goto :found_py

REM Try python3 command
echo.
echo Testing: python3 --version
python3 --version 2>nul
if not errorlevel 1 goto :found3

REM Check common Python installation locations
echo.
echo Searching for Python in common locations...
echo.

if exist "C:\Python312\python.exe" (
    echo Found: C:\Python312\python.exe
    C:\Python312\python.exe --version
    goto :fix_path
)

if exist "C:\Python311\python.exe" (
    echo Found: C:\Python311\python.exe
    C:\Python311\python.exe --version
    goto :fix_path
)

if exist "C:\Python310\python.exe" (
    echo Found: C:\Python310\python.exe
    C:\Python310\python.exe --version
    goto :fix_path
)

if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" (
    echo Found: %LOCALAPPDATA%\Programs\Python\Python312\python.exe
    "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" --version
    goto :fix_path
)

if exist "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" (
    echo Found: %LOCALAPPDATA%\Programs\Python\Python311\python.exe
    "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" --version
    goto :fix_path
)

echo.
echo ============================================
echo   Python NOT FOUND!
echo ============================================
echo.
echo Possible issues:
echo   1. Python is not installed
echo   2. Python was not added to PATH during install
echo   3. You need to restart your computer
echo.
echo Solutions:
echo.
echo   OPTION A: Restart your computer and try again
echo.
echo   OPTION B: Reinstall Python
echo     1. Go to: https://www.python.org/downloads/
echo     2. Download and run the installer
echo     3. CHECK THE BOX: "Add Python to PATH"
echo     4. Click "Install Now"
echo     5. Restart computer
echo.
goto :end

:found_py
echo.
echo SUCCESS! Python is installed using 'py' command
echo.
echo Creating special launcher for you...
call :create_py_launcher
echo.
echo Done! Now use: run_calculator_py.bat
echo.
goto :end

:found
echo.
echo SUCCESS! Python is installed and working!
echo.
echo You can now run: run_calculator_improved.bat
echo.
goto :end

:found3
echo.
echo SUCCESS! Python is installed using 'python3' command
echo.
echo Creating special launcher for you...
call :create_python3_launcher
echo.
echo Done! Now use: run_calculator_python3.bat
echo.
goto :end

:fix_path
echo.
echo ============================================
echo   Python is installed but NOT in PATH!
echo ============================================
echo.
echo SOLUTION 1 (Recommended):
echo   1. Uninstall Python (Settings > Apps > Python)
echo   2. Reinstall Python from python.org
echo   3. CHECK "Add Python to PATH" during install
echo   4. Restart computer
echo.
echo SOLUTION 2 (Quick fix for now):
echo   Restart your computer and try again
echo.
goto :end

:create_py_launcher
echo @echo off > run_calculator_py.bat
echo title Floward Refund Calculator >> run_calculator_py.bat
echo echo Starting Floward Calculator... >> run_calculator_py.bat
echo py -m pip install -r requirements.txt ^>nul 2^>^&1 >> run_calculator_py.bat
echo py -m streamlit run app_streamlit.py >> run_calculator_py.bat
echo pause >> run_calculator_py.bat
exit /b

:create_python3_launcher
echo @echo off > run_calculator_python3.bat
echo title Floward Refund Calculator >> run_calculator_python3.bat
echo echo Starting Floward Calculator... >> run_calculator_python3.bat
echo python3 -m pip install -r requirements.txt ^>nul 2^>^&1 >> run_calculator_python3.bat
echo python3 -m streamlit run app_streamlit.py >> run_calculator_python3.bat
echo pause >> run_calculator_python3.bat
exit /b

:end
echo.
pause


