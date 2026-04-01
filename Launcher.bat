@echo off
setlocal
cd /d "%~dp0"

set "PYTHON_EXE=.venv\Scripts\python.exe"

if exist "%PYTHON_EXE%" (
    "%PYTHON_EXE%" main.py
) else (
    echo [INFO] Virtual environment was not found: %PYTHON_EXE%
    echo [INFO] Trying system Python...
    py main.py
)

if errorlevel 1 (
    echo.
    echo [ERROR] The game failed to start.
    echo [TIP] Run this once in terminal: .venv\Scripts\python.exe -m pip install -r requirements.txt
    echo.
    pause
)
