@echo off
echo ========================================
echo    Global Bangla Voice Typer (Fixed)
echo ========================================
echo.
echo Starting Fixed Global Voice Typer...
echo.
echo Choose your preferred version:
echo 1. Console version (global_voice_typer_fixed.py)
echo 2. GUI version (global_voice_typer_gui_fixed.py)
echo 3. Test typing functionality (test_typing.py)
echo.
set /p choice="Enter your choice (1, 2, or 3): "

if "%choice%"=="1" (
    echo Starting fixed console version...
    python global_voice_typer_fixed.py
) else if "%choice%"=="2" (
    echo Starting fixed GUI version...
    python global_voice_typer_gui_fixed.py
) else if "%choice%"=="3" (
    echo Starting typing test...
    python test_typing.py
) else (
    echo Invalid choice. Starting fixed GUI version by default...
    python global_voice_typer_gui_fixed.py
)

pause 