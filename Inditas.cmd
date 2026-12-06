@echo off
setlocal
set "local_python=%LOCALAPPDATA%\Python\bin\python.exe"

if exist "%local_python%" (
    "%local_python%" "%~dp0urkviz.py"
) else (
    py -3 --version >nul 2>&1
    if errorlevel 1 (
        python "%~dp0urkviz.py"
    ) else (
        py -3 "%~dp0urkviz.py"
    )
)

if errorlevel 1 (
    echo.
    echo Az urkviz inditasahoz Python 3.9 vagy ujabb es Tkinter szukseges.
    pause
    exit /b 1
)
